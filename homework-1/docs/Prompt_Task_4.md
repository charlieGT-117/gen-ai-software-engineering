Update my Flask API to support filtering in GET /transactions.

Requirements:
- Filter by accountId:
  return transactions where fromAccount OR toAccount matches
- Filter by type:
  deposit, withdrawal, transfer
- Filter by date range:
  query params:
    from=YYYY-MM-DD
    to=YYYY-MM-DD
  filter based on transaction timestamp
- Allow combining filters
- Keep code simple and readable
- Do not use a database
- Keep in-memory storage

Only update the GET /transactions endpoint.
Show less
Read c:\Users\Alexandra\Desktop\GenAI and Agentic SE\gen-ai-software-engineering\homework-1\src\app.py
Edit c:\Users\Alexandra\Desktop\GenAI and Agentic SE\gen-ai-software-engineering\homework-1\src\app.py
Added 30 lines
Done. Only list_transactions was touched. Here's how to use the filters:


GET /transactions?accountId=ACC-12AB5
GET /transactions?type=deposit
GET /transactions?from=2025-01-01&to=2025-12-31
GET /transactions?accountId=ACC-12AB5&type=transfer&from=2025-06-01
Key decisions:

accountId matches either fromAccount or toAccount
to date is inclusive — it extends to 23:59:59 of that day so to=2025-01-31 includes all transactions on the 31st
Invalid type returns a 400 with the allowed values listed
Invalid date format returns a 400 instead of a 500
Add Task 4 Option A to my existing Flask banking API.

Implement this endpoint:

GET /accounts/<accountId>/summary

It should return:
- accountId
- totalDeposits
- totalWithdrawals
- numberOfTransactions
- mostRecentTransactionDate

Rules:
- Use existing in-memory transactions list
- Count transactions where the account is either fromAccount or toAccount
- Deposits:
  - deposit to this account increases totalDeposits
  - transfer to this account increases totalDeposits
- Withdrawals:
  - withdrawal from this account increases totalWithdrawals
  - transfer from this account increases totalWithdrawals
- mostRecentTransactionDate should be null if there are no transactions
- Keep code simple and beginner-friendly
- Do not use a database
Read c:\Users\Alexandra\Desktop\GenAI and Agentic SE\gen-ai-software-engineering\homework-1\src\app.py
Edit c:\Users\Alexandra\Desktop\GenAI and Agentic SE\gen-ai-software-engineering\homework-1\src\app.py
Added 38 lines
Added GET /accounts/<accountId>/summary above the existing balance endpoint. Example response:


{
  "accountId": "ACC-12AB5",
  "totalDeposits": 500.00,
  "totalWithdrawals": 150.00,
  "numberOfTransactions": 3,
  "mostRecentTransactionDate": "2026-04-29T10:23:45.123456+00:00"
}
The credit/debit logic follows your rules exactly:

Transaction type	Role of account	Counted as
deposit	toAccount	totalDeposits
transfer	toAccount	totalDeposits
withdrawal	fromAccount	totalWithdrawals
transfer	fromAccount	totalWithdrawals
mostRecentTransactionDate is null when the account has no transactions.

