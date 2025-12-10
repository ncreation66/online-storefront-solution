# Frontend

React + TypeScript frontend for the Online Storefront Solution.

## Setup

1. Install dependencies:
```bash
npm install
```

2. Run the development server:
```bash
npm run dev
```

The frontend will be available at http://localhost:5173

## Project Structure

- `src/main.tsx` - Application entry point
- `src/App.tsx` - Main application component with routing
- `src/components/` - Reusable React components
- `src/pages/` - Page components for different routes

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint

## Routes

- `/` - Home page
- `/builder` - Storefront builder page
- `/admin` - Admin dashboard
- `/storefront/:slug` - Public storefront view (to be implemented)
- `/product/:id` - Product detail page (to be implemented)

