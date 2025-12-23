# Design Decisions

## 1. Flexible Criteria with JSONB
To meet the requirement of "easy to add more kinds of policy checks", I implemented a hybrid database model for `Policies`.
- **Common Fields** (Min Credit Score, Amount, Time in Business) are stored as structured columns for efficient indexing and querying.
- **Custom Criteria** are stored in a `JSONB` column (`custom_criteria`). This allows adding arbitrary rules (e.g., "excluded_industries", "allowed_states") without schema migrations. The matching engine dynamically checks these keys.

## 2. Synchronous Matching for MVP
For the initial version, the matching logic runs synchronously within the API request. 
- **Reason**: Simplifies the architecture and provides immediate feedback to the UI for this demo.
- **Future Improvement**: For high volume or complex rules, this should be moved to a background worker (using Hatchet or Celery) as suggested in the prompt. I scaffolded the code to separate the `MatchingEngine` class so it can be easily invoked by a worker.

## 3. Tech Stack Selection
- **FastAPI**: Chosen for speed, type safety (Pydantic), and easy async DB support.
- **React + Tailwind**: Modern standard for responsive UIs. Tailwind allows rapid UI development without writing custom CSS files.
- **SQLAlchemy Async**: Future-proofs the database layer for high concurrency.

## 4. Missing PDF Resources
The prompt mentioned 5 PDF files with lender guidelines, but they were not present in the environment.
- **Decision**: I implemented a generic matching engine that supports the *types* of rules likely found in those PDFs (Credit Score, Amount Limits, Industry Exclusions). The "Policy Manager" UI allowing users to input these rules manually substitutes for the static parsing of PDFs in this phase.
- **Extensibility**: The system is designed so that a "PDF Parser" service could be built later to automatically populate the `Policy` table.
