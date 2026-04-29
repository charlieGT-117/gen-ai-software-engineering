from flask import Flask, request, jsonify
from datetime import datetime, timezone
import uuid
import re

app = Flask(__name__)

transactions = {}

VALID_CURRENCIES = {"USD", "EUR", "GBP", "JPY", "CAD", "AUD"}
VALID_TYPES = {"deposit", "withdrawal", "transfer"}
ACCOUNT_PATTERN = re.compile(r"^ACC-[A-Za-z0-9]{5}$")


def validate_transaction(data):
    errors = []

    amount = data.get("amount")
    if amount is None:
        errors.append({"field": "amount", "message": "Amount is required"})
    elif not isinstance(amount, (int, float)) or isinstance(amount, bool):
        errors.append({"field": "amount", "message": "Amount must be a positive number"})
    elif amount <= 0:
        errors.append({"field": "amount", "message": "Amount must be a positive number"})
    elif round(amount, 2) != amount:
        errors.append({"field": "amount", "message": "Amount must have at most 2 decimal places"})

    for field in ("fromAccount", "toAccount"):
        value = data.get(field)
        if not value:
            errors.append({"field": field, "message": f"{field} is required"})
        elif not ACCOUNT_PATTERN.match(value):
            errors.append({"field": field, "message": f"{field} must follow the format ACC-XXXXX (e.g. ACC-12AB5)"})

    currency = data.get("currency")
    if not currency:
        errors.append({"field": "currency", "message": "Currency is required"})
    elif currency not in VALID_CURRENCIES:
        errors.append({"field": "currency", "message": f"Currency must be one of: {', '.join(sorted(VALID_CURRENCIES))}"})

    tx_type = data.get("type")
    if not tx_type:
        errors.append({"field": "type", "message": "Type is required"})
    elif tx_type not in VALID_TYPES:
        errors.append({"field": "type", "message": "Type must be one of: deposit, withdrawal, transfer"})

    return errors


@app.route("/transactions", methods=["POST"])
def create_transaction():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    errors = validate_transaction(data)
    if errors:
        return jsonify({"error": "Validation failed", "details": errors}), 400

    transaction = {
        "id": str(uuid.uuid4()),
        "fromAccount": data["fromAccount"],
        "toAccount": data["toAccount"],
        "amount": data["amount"],
        "currency": data["currency"],
        "type": data["type"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "status": "completed",
    }
    transactions[transaction["id"]] = transaction
    return jsonify(transaction), 201


@app.route("/transactions", methods=["GET"])
def list_transactions():
    account_id = request.args.get("accountId")
    tx_type = request.args.get("type")
    from_date = request.args.get("from")
    to_date = request.args.get("to")

    # Validate date params early so we can return a clear error
    try:
        from_dt = datetime.fromisoformat(from_date).replace(tzinfo=timezone.utc) if from_date else None
        to_dt = datetime.fromisoformat(to_date).replace(tzinfo=timezone.utc) if to_date else None
    except ValueError:
        return jsonify({"error": "Invalid date format. Use YYYY-MM-DD"}), 400

    result = list(transactions.values())

    if account_id:
        result = [t for t in result if t["fromAccount"] == account_id or t["toAccount"] == account_id]

    if tx_type:
        if tx_type not in VALID_TYPES:
            return jsonify({"error": f"type must be one of: {', '.join(sorted(VALID_TYPES))}"}), 400
        result = [t for t in result if t["type"] == tx_type]

    if from_dt:
        result = [t for t in result if datetime.fromisoformat(t["timestamp"]) >= from_dt]

    if to_dt:
        # Include the entire to_date day by moving to end of day
        to_dt = to_dt.replace(hour=23, minute=59, second=59)
        result = [t for t in result if datetime.fromisoformat(t["timestamp"]) <= to_dt]

    return jsonify(result), 200


@app.route("/transactions/<transaction_id>", methods=["GET"])
def get_transaction(transaction_id):
    transaction = transactions.get(transaction_id)
    if not transaction:
        return jsonify({"error": "Transaction not found"}), 404
    return jsonify(transaction), 200


@app.route("/accounts/<account_id>/summary", methods=["GET"])
def get_summary(account_id):
    total_deposits = 0.0
    total_withdrawals = 0.0
    most_recent_date = None

    for t in transactions.values():
        is_from = t["fromAccount"] == account_id
        is_to = t["toAccount"] == account_id

        if not is_from and not is_to:
            continue

        # Credits: deposit/transfer into this account
        if is_to and t["type"] in ("deposit", "transfer"):
            total_deposits += t["amount"]

        # Debits: withdrawal/transfer out of this account
        if is_from and t["type"] in ("withdrawal", "transfer"):
            total_withdrawals += t["amount"]

        if most_recent_date is None or t["timestamp"] > most_recent_date:
            most_recent_date = t["timestamp"]

    account_transactions = [
        t for t in transactions.values()
        if t["fromAccount"] == account_id or t["toAccount"] == account_id
    ]

    return jsonify({
        "accountId": account_id,
        "totalDeposits": round(total_deposits, 2),
        "totalWithdrawals": round(total_withdrawals, 2),
        "numberOfTransactions": len(account_transactions),
        "mostRecentTransactionDate": most_recent_date,
    }), 200


@app.route("/accounts/<account_id>/balance", methods=["GET"])
def get_balance(account_id):
    balance = 0.0
    for t in transactions.values():
        if t["toAccount"] == account_id:
            balance += t["amount"]
        if t["fromAccount"] == account_id:
            balance -= t["amount"]
    return jsonify({"accountId": account_id, "balance": round(balance, 2)}), 200


if __name__ == "__main__":
    app.run(port=3000, debug=True)
