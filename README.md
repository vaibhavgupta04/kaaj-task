# Lender Matching Platform

A loan underwriting and lender matching system built with Python (FastAPI) and TypeScript (React).

## Architecture

- **Backend**: FastAPI with async PostgreSQL (SQLAlchemy). 
  - Uses a matching engine to evaluate loan applications against lender policies.
  - Supports extensible policy rules via JSON criteria.
- **Frontend**: React (Vite) + TailwindCSS.
  - Provides forms for applications and policy management.
- **Database**: PostgreSQL.

## Prerequisites

- Python 3.9+
- Node.js 18+
- PostgreSQL running locally (default: `postgresql://postgres:postgres@localhost:5432/lender_matching`)

## Setup Instructions

### Backend

1. Navigate to `backend`:
   ```bash
   cd backend
   ```
2. create virtual env and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Run the server:
   ```bash
   python app/main.py
   ```
   Server runs at `http://localhost:8000`. API Docs at `http://localhost:8000/docs`.

### Frontend

1. Navigate to `frontend`:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```
   App runs at `http://localhost:5173`.

## Features

- **Application Submission**: Submit business details, FICO scores, and loan requests.
- **Matching Engine**: Automatically matches applications against lender policies.
  - Checks for Credit Score, Loan Amount, Time in Business, and Industry exclusions.
- **Policy Management**: Add new lenders and configure their criteria dynamically.
- **Fit Score**: Ranks lenders based on simple fit logic (Credit score, Revenue bonuses).

## Tests

Run backend tests:
```bash
cd backend
pytest
```
