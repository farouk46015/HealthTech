# Patient Management System

A modern Next.js application for managing patient records with a clean, professional interface.

## Features

- **Patient List View**: Browse all patients with search and filtering capabilities
- **Patient Detail View**: View detailed patient information with delete functionality
- **Modern UI**: Beautiful gradient designs with responsive layout
- **Type Safety**: Full TypeScript implementation
- **Comprehensive Testing**: Unit tests for all components and utilities

## Getting Started

### Prerequisites

- Node.js 18+ 
- Yarn or npm
- Backend API server running on port 8000

### Installation

1. Clone the repository
2. Install dependencies:
```bash
yarn install
# or
npm install
```

3. Create environment file:
```bash
cp .env.example .env.local
```

4. Update `.env.local` with your API base URL:
```
NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8000
```

5. Run the development server:
```bash
yarn dev
# or
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) to view the application.

## Testing

Run the test suite:

```bash
# Run all tests
yarn test

# Run tests in watch mode
yarn test:watch

# Run tests with coverage
yarn test:coverage
```

### Test Structure

- `src/components/__tests__/` - Component tests
- `src/utils/__tests__/` - Utility function tests
- `src/types/__tests__/` - Type definition tests

## API Integration

The application connects to a Django REST API with the following endpoints:

- `GET /api/patients/` - List all patients
- `GET /api/patients/{id}/` - Get patient details
- `DELETE /api/patients/{id}/` - Delete patient

## Project Structure

```
src/
├── app/                    # Next.js app router pages
├── components/             # React components
│   ├── PatientsList.tsx   # Patient list component
│   ├── PatientDetail.tsx  # Patient detail component
│   └── __tests__/         # Component tests
├── types/                  # TypeScript type definitions
├── utils/                  # Utility functions
│   ├── api.ts             # API configuration
│   └── __tests__/         # Utility tests
└── ...
```

## Environment Variables

- `NEXT_PUBLIC_API_BASE_URL` - Base URL for the API server

## Technologies Used

- **Next.js 15** - React framework
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **Jest** - Testing framework
- **React Testing Library** - Component testing utilities

## CI/CD Pipeline

This project uses GitHub Actions for continuous integration and deployment:

### Workflows

1. **Main CI/CD Pipeline** (`.github/workflows/ci-cd.yml`)
   - Runs on push to `main` and `develop` branches
   - Includes: linting, type checking, testing, building, security scanning
   - Deploys to staging (develop) and production (main)

2. **Pull Request Checks** (`.github/workflows/pr-checks.yml`)
   - Validates PRs with quick checks
   - Adds automated comments with results

3. **Dependency Updates** (`.github/workflows/dependency-update.yml`)
   - Weekly automated dependency updates
   - Creates PRs with updated packages

### Required Secrets

Set these in your GitHub repository settings:

```
PROD_API_BASE_URL          # Production API URL
DEV_API_BASE_URL           # Development API URL
VERCEL_TOKEN               # Vercel deployment token
VERCEL_ORG_ID              # Vercel organization ID
VERCEL_PROJECT_ID          # Vercel project ID
SNYK_TOKEN                 # Snyk security scanning token (optional)
SLACK_WEBHOOK              # Slack notifications webhook (optional)
```

### Pipeline Features

- ✅ **Automated Testing** - Full test suite with coverage
- ✅ **Code Quality** - ESLint and TypeScript checks
- ✅ **Security Scanning** - Dependency audits and Snyk integration
- ✅ **Multi-environment Builds** - Separate staging and production builds
- ✅ **Automated Deployment** - Deploy to Vercel on branch pushes
- ✅ **Dependency Management** - Weekly automated updates
- ✅ **Notifications** - Slack integration for deployment status

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for new functionality
5. Run the test suite (`yarn test`)
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request
