
from datetime import date
from decimal import Decimal, InvalidOperation

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from extensions import db, csrf
from models import Transaction

transactions = Blueprint(
    "transactions",
    __name__,
    url_prefix="/api/transactions"
)

# Temporary development exemption for JSON API testing.
# We'll add proper CSRF handling before production deployment.
csrf.exempt(transactions)


@transactions.route("/", methods=["GET"])
@login_required
def get_transactions():
    records = (
        Transaction.query
        .filter_by(user_id=current_user.id)
        .order_by(Transaction.date.desc(), Transaction.id.desc())
        .all()
    )

    return jsonify([t.to_dict() for t in records]), 200


@transactions.route("/", methods=["POST"])
@login_required
def add_transaction():
    data = request.get_json(silent=True) or {}

    tx_type = data.get("type")
    title = data.get("title", "").strip()
    category = data.get("category", "").strip()
    amount = data.get("amount")
    tx_date = data.get("date")

    if tx_type not in ["income", "expense"]:
        return jsonify({"error": "Type must be income or expense"}), 400

    if not title or not category:
        return jsonify({"error": "Title and category are required"}), 400

    if len(title) > 60 or len(category) > 30:
        return jsonify({"error": "Title or category is too long"}), 400

    try:
        amount = Decimal(str(amount))
        if not amount.is_finite() or amount <= 0:
            raise InvalidOperation
    except (InvalidOperation, ValueError, TypeError):
        return jsonify({"error": "Amount must be a positive number"}), 400

    try:
        tx_date = date.fromisoformat(tx_date)
    except (ValueError, TypeError):
        return jsonify({"error": "Date must be in YYYY-MM-DD format"}), 400

    transaction = Transaction(
        user_id=current_user.id,
        type=tx_type,
        title=title,
        amount=amount,
        category=category,
        date=tx_date
    )

    db.session.add(transaction)
    db.session.commit()

    return jsonify(transaction.to_dict()), 201


@transactions.route("/<int:transaction_id>", methods=["PUT"])
@login_required
def update_transaction(transaction_id):
    transaction = Transaction.query.filter_by(
        id=transaction_id,
        user_id=current_user.id
    ).first()

    if not transaction:
        return jsonify({"error": "Transaction not found"}), 404

    data = request.get_json(silent=True) or {}

    tx_type = data.get("type")
    title = data.get("title")
    category = data.get("category")
    amount = data.get("amount")
    tx_date = data.get("date")

    if not isinstance(title, str) or not isinstance(category, str):
        return jsonify({"error": "Title and category are required"}), 400

    title = title.strip()
    category = category.strip()

    if tx_type not in ["income", "expense"]:
        return jsonify({"error": "Type must be income or expense"}), 400

    if not title or not category:
        return jsonify({"error": "Title and category are required"}), 400

    if len(title) > 60 or len(category) > 30:
        return jsonify({"error": "Title or category is too long"}), 400

    try:
        amount = Decimal(str(amount))
        if not amount.is_finite() or amount <= 0:
            raise InvalidOperation
    except (InvalidOperation, ValueError, TypeError):
        return jsonify({"error": "Amount must be a positive number"}), 400

    try:
        tx_date = date.fromisoformat(tx_date)
    except (ValueError, TypeError):
        return jsonify({"error": "Date must be in YYYY-MM-DD format"}), 400

    transaction.type = tx_type
    transaction.title = title
    transaction.category = category
    transaction.amount = amount
    transaction.date = tx_date

    db.session.commit()

    return jsonify(transaction.to_dict()), 200


@transactions.route("/<int:transaction_id>", methods=["DELETE"])
@login_required
def delete_transaction(transaction_id):
    transaction = Transaction.query.filter_by(
        id=transaction_id,
        user_id=current_user.id
    ).first()

    if not transaction:
        return jsonify({"error": "Transaction not found"}), 404

    db.session.delete(transaction)
    db.session.commit()

    return jsonify({"message": "Transaction deleted"}), 200
