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

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request
