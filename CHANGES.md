# CHANGES.md

## Major Issues Identified
- SQL injection vulnerabilities due to string interpolation in SQL queries.
- Lack of input validation for API endpoints.
- Plain string responses instead of JSON.
- No error handling or proper HTTP status codes.
- Database connection not properly managed (single global connection).
- Poor separation of concerns and code organization.

## Changes Made
- Used parameterized queries to prevent SQL injection.
- Added input validation for all endpoints.
- Changed all responses to JSON format using Flask's jsonify.
- Implemented error handling and proper HTTP status codes.
- Refactored database connection logic to use a function and close connections after use.
- Improved function and variable naming for clarity.
- Updated port to 5000 for consistency with instructions.

## Assumptions & Trade-offs
- Passwords are stored in plaintext for legacy compatibility; in production, use hashing.
- No authentication or authorization added, as per instructions.
- Did not add new features or endpoints.

## What I Would Do With More Time
- Add password hashing and authentication.
- Add more comprehensive tests and validation.
- Further modularize code (e.g., using Blueprints, models).
- Add logging and configuration management.

## AI Usage
- Used GitHub Copilot to identify issues, refactor code, and generate documentation.
- All code changes were reviewed and modified for correctness and clarity.
