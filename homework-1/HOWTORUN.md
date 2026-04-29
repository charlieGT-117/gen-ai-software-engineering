# ▶️ How to Run the application
# How to Run

## 1. Setup

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 2. Run server

```bash
python src/app.py
```

Server runs at:
http://localhost:3000

## 3. Test

Create transaction:

```bash
Invoke-RestMethod -Uri "http://localhost:3000/transactions" -Method POST -ContentType "application/json" -Body (@{
  fromAccount="ACC-12345"
  toAccount="ACC-67890"
  amount=100.50
  currency="USD"
  type="transfer"
} | ConvertTo-Json)
```

Get transactions:

```bash
Invoke-RestMethod "http://localhost:3000/transactions"
```

Get balance:

```bash
Invoke-RestMethod "http://localhost:3000/accounts/ACC-12345/balance"
```
