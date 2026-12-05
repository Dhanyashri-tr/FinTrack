
from flask import Flask, render_template, jsonify
from extensions import migrate
from config import Config
from extensions import db, login_manager, csrf
from models import User
from routes.auth import auth
from routes.transactions import transactions
from routes.budgets import budgets

def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)
    app.register_blueprint(auth)
    app.register_blueprint(transactions)
    app.register_blueprint(budgets)

    # User loader for Flask-Login
    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # Home page
    @app.route("/")
    def index():
        return render_template("index.html")

    # Backend health check
    @app.route("/api/health")
    def health():
        return jsonify({
            "status": "success",
            "message": "FinTrack backend is running!",
            "database": "SQLite"
        })

    # Create database tables
    with app.app_context():
        db.create_all()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
