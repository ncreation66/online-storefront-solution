# Backend API

FastAPI-based backend service for the Online Storefront Solution.

## Setup

1. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -e .
```

3. Run the development server:
```bash
uvicorn app.main:app --reload
```

The API will be available at http://localhost:8000

## Project Structure

- `src/app/main.py` - FastAPI application entry point
- `src/app/api/` - API route handlers
- `src/app/core/` - Core configuration and security utilities
- `src/app/models/` - Database models
- `src/app/db/` - Database connection and session management
- `tests/` - Test files

## API Endpoints

- `GET /health` - Health check endpoint
- `POST /api/auth/login` - User authentication
- `GET /api/storefronts/` - List storefronts
- `POST /api/storefronts/` - Create a storefront
- `GET /api/products/` - List products
- `POST /api/products/` - Create a product

