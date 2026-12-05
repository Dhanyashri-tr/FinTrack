# FinTrack – Personal Finance Manager

FinTrack is a web-based personal finance management application designed to help users manage their income, expenses, savings, and monthly budgets in one place.

The application provides an interactive dashboard and financial analytics that allow users to monitor their spending patterns, track transactions, and make better financial decisions.

## Features

- **User Authentication:** Secure user registration, login, and logout.
- **Dashboard:** View total balance, income, expenses, savings, and recent transactions.
- **Transaction Management:** Add, edit, delete, search, filter, and sort income and expense records.
- **Financial Analytics:** Analyze monthly income, expenses, net savings, savings rate, and expense categories through interactive charts.
- **CSV Export:** Export financial transaction records for reporting and further analysis.
- **Budget Management:** Create, update, and delete monthly budgets for different spending categories.
- **Budget Tracking:** Monitor spending against budget limits and view remaining amounts.
- **Profile Management:** Update account details and change passwords.
- **Data Privacy:** Users can access and manage only their own financial records.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLAlchemy | Database ORM |
| SQLite | Local development database |
| PostgreSQL | Production database option |
| HTML5 | Web page structure |
| CSS3 | Styling and layout |
| JavaScript | Frontend interactions |
| Bootstrap | UI components and layout |
| Chart.js | Financial data visualization |
| Flask-Login | User authentication and session management |
| Flask-WTF | CSRF protection |
| Werkzeug | Password hashing and security utilities |

## Project Structure

```text
FinTrack/
│
├── app.py
├── models.py
├── requirements.txt
├── templates/
│   └── index.html
├── static/
│   ├── css/
│   ├── js/
│   └── images/
├── instance/
│   └── fintrack.db
├── README.md
└── .gitignore
```

*The project structure shown above is illustrative. It should be adjusted to match the actual files and folders in the repository.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/FinTrack.git
cd FinTrack
```

Replace `your-username` with your GitHub username.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Application

Configure the Flask secret key and database settings required by the application.

For security reasons, secret keys, passwords, and environment-specific credentials should not be committed to GitHub.

### 6. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

Register a new account or log in to start managing your finances.

## Database Design

FinTrack uses SQLAlchemy for database operations and record management.

The main database entities are:

- **User:** Stores user account and authentication information.
- **Transaction:** Stores income and expense records associated with individual users.
- **Budget:** Stores monthly spending limits for different categories.

SQLite is used for local development. PostgreSQL can be configured for production deployment.

## Security

The application incorporates the following security practices:

- Password hashing
- Session-based authentication
- User-specific data access
- CSRF protection for state-changing requests
- Authentication protection for restricted features

## Project Status

FinTrack is a functional personal finance management web application developed as an internship project.

The core modules include user authentication, transaction management, budgeting, financial analytics, CSV export, and profile management.

The application has been tested locally. Additional features and deployment improvements can be introduced in future versions.

## Project Demo
This video demonstrates the working of FinTrack, a Personal Finance Manager web application developed as an internship project.

The demo showcases the application's main features, user interface, and financial management capabilities.
## Future Enhancements

- Recurring transaction management
- Financial goal tracking
- Email notifications for budget limits
- Enhanced mobile responsiveness
- Cloud deployment
- PDF financial report generation
- Advanced financial insights and spending analysis

## Project Purpose

FinTrack was developed as an internship project to apply full-stack web development concepts in a practical application.

The project demonstrates the use of backend programming, database management, authentication, frontend development, data visualization, and financial record management.

## Author

**Project Name:** FinTrack – Personal Finance Manager  
**Developer:** T R DHANYASHRI  


---

*FinTrack helps users track their money, understand their spending habits, and make more informed financial decisions.*
