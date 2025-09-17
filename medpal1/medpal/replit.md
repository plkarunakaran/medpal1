# MedPal - Personal Health & Medicine Tracker

## Overview

MedPal is a comprehensive health management application that helps users track medications, manage appointments, monitor health metrics, and maintain emergency contacts. The application features a modern web interface with mobile-first responsive design, real-time medication reminders, family sharing capabilities, and emergency SOS functionality.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: React 18 with TypeScript and Vite for fast development and hot module replacement
- **UI Components**: Radix UI primitives with shadcn/ui component library providing accessible, customizable components
- **Styling**: Tailwind CSS with CSS custom properties for theming, responsive design, and consistent styling
- **State Management**: TanStack React Query for server state caching and synchronization, with React hooks for local component state
- **Routing**: Wouter for lightweight client-side routing with minimal bundle size
- **Forms**: React Hook Form with Zod validation for type-safe form handling and client-side validation
- **Build System**: Vite with TypeScript compilation, path aliases, and development optimizations

### Backend Architecture
- **Runtime**: Node.js with TypeScript for type safety across the full stack
- **Framework**: Express.js providing RESTful API endpoints with middleware support
- **Database ORM**: Drizzle ORM for type-safe database operations and schema management
- **Authentication**: Replit Auth integration with OpenID Connect for secure user authentication
- **Session Management**: Express sessions with PostgreSQL storage using connect-pg-simple
- **API Design**: RESTful endpoints with consistent error handling and request/response validation

### Database Architecture
- **Primary Database**: PostgreSQL with Neon serverless driver for scalable cloud deployment
- **Schema Management**: Drizzle migrations with TypeScript schema definitions
- **Core Entities**:
  - Users with profile information and authentication metadata
  - Medications with dosage, scheduling, and visual pill identification properties
  - Appointments with datetime, location, provider, and type categorization
  - Health metrics for tracking vital signs and measurements over time
  - Emergency contacts for SOS functionality with relationship and priority data
  - Family sharing permissions for access control and data visibility
  - Reminder logs for medication adherence tracking and reporting
  - Sessions table for secure authentication state management

### Authentication & Authorization
- **Primary Authentication**: Replit Auth with OpenID Connect for secure, standards-based login
- **Session Storage**: PostgreSQL-backed sessions with automatic cleanup and TTL management
- **User Management**: Automatic user profile creation and updates from OIDC claims
- **Access Control**: User-scoped data access with owner-only permissions for all personal health data
- **Security**: HTTPS-only cookies, CSRF protection, and secure session handling

### External Dependencies
- **Database**: Neon PostgreSQL serverless for cloud-native database hosting
- **Authentication**: Replit Auth service for user identity and access management
- **UI Framework**: Radix UI primitives for accessible component foundations
- **Validation**: Zod for runtime type checking and schema validation
- **Styling**: Tailwind CSS for utility-first styling system
- **Development**: Vite for build tooling and development server
- **Deployment**: Configured for Replit hosting with environment-based configuration