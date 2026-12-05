
from datetime import date
from decimal import Decimal, InvalidOperation

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from sqlalchemy import func

from extensions import db, csrf
from models import Budget, Transaction


budgets = Blueprint(
    "budgets",
    __name__,
    url_prefix="/api/budgets"
)

# Temporary development exemption.
# Add proper CSRF handling before production deployment.
csrf.exempt(budgets)


def budget_to_dict(budget):
    today = date.today()
    month_start = today.replace(day=1)

    # Calculate this month's expenses for this category
    spent = (
        db.session.query(func.sum(Transaction.amount))
        .filter(
            Transaction.user_id == current_user.id,
            Transaction.type == "expense",
            Transaction.category == budget.category,
            Transaction.date >= month_start,
            Transaction.date <= today
        )
        .scalar()
    ) or Decimal("0.00")

    limit = Decimal(str(budget.monthly_limit))
    spent = Decimal(str(spent))

    remaining = limit - spent
    percentage = float((spent / limit) * 100) if limit > 0 else 0

    return {
        "id": budget.id,
        "category": budget.category,
        "monthly_limit": float(limit),
        "spent": float(spent),
        "remaining": float(remaining),
        "percentage": round(percentage, 2),
        "exceeded": spent > limit
    }


@budgets.route("/", methods=["GET"])
@login_required
def get_budgets():
    records = Budget.query.filter_by(
        user_id=current_user.id
    ).order_by(Budget.category.asc()).all()

    return jsonify([budget_to_dict(b) for b in records]), 200


@budgets.route("/", methods=["POST"])
@login_required
def create_or_update_budget():
    data = request.get_json(silent=True) or {}

    category = data.get("category", "").strip()
    monthly_limit = data.get("monthly_limit")

    if not category:
        return jsonify({"error": "Category is required"}), 400

    if len(category) > 30:
        return jsonify({"error": "Category must be 30 characters or fewer"}), 400

    try:
        monthly_limit = Decimal(str(monthly_limit))

        if not monthly_limit.is_finite() or monthly_limit <= 0:
            raise InvalidOperation

    except (InvalidOperation, ValueError, TypeError):
        return jsonify({"error": "Monthly limit must be a positive number"}), 400

    budget = Budget.query.filter_by(
        user_id=current_user.id,
        category=category
    ).first()

    if budget:
        budget.monthly_limit = monthly_limit
        message = "Budget updated"
    else:
        budget = Budget(
            user_id=current_user.id,
            category=category,
            monthly_limit=monthly_limit
        )
        db.session.add(budget)
        message = "Budget created"

    db.session.commit()

    return jsonify({
        "message": message,
        "budget": budget_to_dict(budget)
    }), 200

@budgets.route("/<int:budget_id>", methods=["PUT"])
@login_required
def update_budget(budget_id):
    data = request.get_json(silent=True) or {}

    category = data.get("category", "").strip()
    monthly_limit = data.get("monthly_limit")

    if not category:
        return jsonify({"error": "Category is required"}), 400

    try:
        monthly_limit = float(monthly_limit)
    except (TypeError, ValueError):
        return jsonify({"error": "Enter a valid monthly limit"}), 400

    if monthly_limit <= 0:
        return jsonify({"error": "Monthly limit must be greater than zero"}), 400

    budget = Budget.query.filter_by(
        id=budget_id,
        user_id=current_user.id
    ).first()

    if not budget:
        return jsonify({"error": "Budget not found"}), 404

    duplicate = Budget.query.filter_by(
        user_id=current_user.id,
        category=category
    ).first()

    if duplicate and duplicate.id != budget.id:
        return jsonify({
            "error": "A budget already exists for this category"
        }), 409

    budget.category = category
    budget.monthly_limit = monthly_limit

    db.session.commit()

    return jsonify({
        "message": "Budget updated successfully",
        "budget": budget_to_dict(budget)
    }), 200

@budgets.route("/<int:budget_id>", methods=["DELETE"])
@login_required
def delete_budget(budget_id):
    budget = Budget.query.filter_by(
        id=budget_id,
        user_id=current_user.id
    ).first()

    if not budget:
        return jsonify({"error": "Budget not found"}), 404

    db.session.delete(budget)
    db.session.commit()

    return jsonify({"message": "Budget deleted"}), 200
