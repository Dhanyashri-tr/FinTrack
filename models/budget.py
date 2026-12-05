
from extensions import db


class Budget(db.Model):
    __tablename__ = "budgets"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    category = db.Column(db.String(30), nullable=False)

    monthly_limit = db.Column(
        db.Numeric(12, 2),
        nullable=False
    )

    __table_args__ = (
        db.UniqueConstraint(
            "user_id",
            "category",
            name="unique_user_category_budget"
        ),
    )
