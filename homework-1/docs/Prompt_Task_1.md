Build a minimal REST API using Python Flask in a single file: src/app.py.

Requirements:
- Use in-memory storage only, no database
- Run on port 3000
- Implement these endpoints:
  - POST /transactions: create a new transaction
  - GET /transactions: list all transactions
  - GET /transactions/<id>: get transaction by ID
  - GET /accounts/<accountId>/balance: get account balance
- Transaction model:
  id: auto-generated string
  fromAccount: string
  toAccount: string
  amount: number
  currency: string
  type: deposit, withdrawal, or transfer
  timestamp: ISO 8601 datetime
  status: completed
- Validate that amount is a positive number
- Return HTTP status codes 201, 200, 400, and 404 where appropriate
- Include basic error handling
- Keep the code simple and readable for a beginner
- Do not use SQLAlchemy or any database

Output only the code for src/app.py.