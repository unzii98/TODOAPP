# Quickstart Guide: Todo Web Application

## Prerequisites

- Node.js 18+ installed
- PostgreSQL database (local or hosted on Neon)
- Git for version control

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd todo-web-app
   ```

2. Install dependencies:
   ```bash
   cd frontend
   npm install
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env.local
   ```
   
   Update the `.env.local` file with your database connection details:
   ```
   DATABASE_URL="postgresql://username:password@localhost:5432/todoapp"
   ```

4. Set up the database:
   ```bash
   npx prisma migrate dev
   ```

5. Run the development server:
   ```bash
   npm run dev
   ```

6. Open [http://localhost:3000](http://localhost:3000) in your browser to see the application.

## Available Scripts

- `npm run dev` - Start the development server
- `npm run build` - Build the application for production
- `npm run start` - Start the production server
- `npm run test` - Run unit tests
- `npm run test:e2e` - Run end-to-end tests

## Project Structure

- `src/app/` - Next.js app router pages and layouts
- `src/components/` - Reusable UI components
- `src/lib/` - Utility functions and constants
- `src/services/` - API service functions
- `src/types/` - TypeScript type definitions
- `prisma/` - Prisma schema and migrations
- `__tests__/` - Test files