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