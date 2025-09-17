#!/usr/bin/env python3
"""
SMS Service for MedPal Emergency SOS
Integrates with Twilio to send emergency alerts with medical summaries
"""

import os
import sys
import json
from twilio.rest import Client

# Twilio credentials from environment
TWILIO_ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.environ.get("TWILIO_PHONE_NUMBER")

def send_emergency_sms(to_phone_number: str, user_name: str, location: dict = None, medications: list = [], medical_notes: str = ""):
    """
    Send an emergency SOS SMS with medical summary
    
    Args:
        to_phone_number: Emergency contact phone number
        user_name: Name of the person in emergency
        location: Dict with latitude/longitude if available
        medications: List of active medications
        medical_notes: Additional medical information
    """
    
    if not all([TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE_NUMBER]):
        raise ValueError("Missing Twilio credentials. Please check environment variables.")
    
    try:
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        
        # Build emergency message
        message_parts = [
            f"🚨 EMERGENCY ALERT 🚨",
            f"",
            f"Person: {user_name}",
            f"Time: {location.get('timestamp', 'Unknown') if location else 'Unknown'}",
        ]
        
        # Add location if available
        if location and location.get('latitude') and location.get('longitude'):
            lat, lng = location['latitude'], location['longitude']
            message_parts.extend([
                f"",
                f"📍 LOCATION:",
                f"Coordinates: {lat:.6f}, {lng:.6f}",
                f"Maps: https://maps.google.com/?q={lat},{lng}"
            ])
        
        # Add medications if any
        if medications:
            message_parts.extend([
                f"",
                f"💊 ACTIVE MEDICATIONS:"
            ])
            for med in medications[:5]:  # Limit to 5 medications for SMS length
                med_info = f"• {med.get('name', 'Unknown')}"
                if med.get('dosage'):
                    med_info += f" ({med['dosage']})"
                message_parts.append(med_info)
            
            if len(medications) > 5:
                message_parts.append(f"• ... and {len(medications) - 5} more")
        
        # Add medical notes if provided
        if medical_notes:
            message_parts.extend([
                f"",
                f"ℹ️  MEDICAL INFO:",
                medical_notes[:100] + ("..." if len(medical_notes) > 100 else "")
            ])
        
        # Final instructions
        message_parts.extend([
            f"",
            f"This is an automated emergency alert from MedPal.",
            f"Please respond immediately or contact emergency services."
        ])
        
        # Join message parts
        full_message = "\n".join(message_parts)
        
        # Send SMS
        message_response = client.messages.create(
            body=full_message,
            from_=TWILIO_PHONE_NUMBER,
            to=to_phone_number
        )
        
        return {
            "success": True,
            "message_sid": message_response.sid,
            "to": to_phone_number,
            "message_length": len(full_message)
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "to": to_phone_number
        }

def main():
    """
    CLI entry point - reads JSON from stdin and sends SMS
    Expected JSON format:
    {
        "to_phone_number": "+1234567890",
        "user_name": "John Doe", 
        "location": {"latitude": 40.7128, "longitude": -74.0060, "timestamp": "2023-..."},
        "medications": [{"name": "Aspirin", "dosage": "81mg"}, ...],
        "medical_notes": "Type 2 diabetes, allergic to penicillin"
    }
    """
    
    try:
        # Read JSON input from stdin
        input_data = json.loads(sys.stdin.read())
        
        result = send_emergency_sms(
            to_phone_number=input_data["to_phone_number"],
            user_name=input_data["user_name"],
            location=input_data.get("location"),
            medications=input_data.get("medications", []),
            medical_notes=input_data.get("medical_notes", "")
        )
        
        # Output result as JSON
        print(json.dumps(result))
        
    except json.JSONDecodeError as e:
        error_result = {"success": False, "error": f"Invalid JSON input: {str(e)}"}
        print(json.dumps(error_result))
        sys.exit(1)
        
    except KeyError as e:
        error_result = {"success": False, "error": f"Missing required field: {str(e)}"}
        print(json.dumps(error_result))
        sys.exit(1)
        
    except Exception as e:
        error_result = {"success": False, "error": str(e)}
        print(json.dumps(error_result))
        sys.exit(1)

if __name__ == "__main__":
    main()