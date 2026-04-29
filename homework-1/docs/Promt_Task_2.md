Update my existing Flask banking API for Task 2 validation.

Requirements:
- Validate amount:
  - must be a positive number
  - maximum 2 decimal places
- Validate account numbers:
  - format must be ACC-XXXXX
  - X can be letters or numbers
- Validate currency:
  - only accept USD, EUR, GBP, JPY, CAD, AUD
- Validate type:
  - only deposit, withdrawal, transfer
- Return this format for validation errors:
{
  "error": "Validation failed",
  "details": [
    {"field": "amount", "message": "Amount must be a positive number"}
  ]
}
- Keep in-memory storage only
- Keep the code beginner-friendly
- Do not add a database