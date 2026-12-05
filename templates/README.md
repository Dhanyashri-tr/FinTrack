# FinTrack – Personal Finance Manager

FinTrack is a web-based personal finance management application developed to help users manage their income, expenses, savings, and monthly budgets in one place.

The application provides a simple dashboard and financial analytics to help users understand their spending habits and maintain better control over their finances.

## Features

- **User Authentication:** Register, log in, and log out securely.
- **Dashboard:** View total balance, income, expenses, savings, and recent transactions.
- **Transaction Management:** Add, edit, delete, search, filter, and sort income and expense records.
- **Financial Analytics:** View monthly income, expenses, net savings, savings rate, and expense category charts.
- **Monthly Reports:** Export financial transaction data as a CSV report.
- **Budget Management:** Create, update, and delete monthly category budgets.
- **Spending Overview:** Track the amount spent and the remaining budget.
- **Profile Management:** Update account details and change passwords.
- **Data Privacy:** Each user can access only their own financial records.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| SQLAlchemy | Database ORM |
| SQLite | Local database |
| PostgreSQL | Production database option |
| HTML5 | Web page structure |
| CSS3 | Styling and responsive UI |
| JavaScript | Frontend interactions |
| Bootstrap | UI components and layout |
| Chart.js | Financial charts |
| Flask-Login | User session management |
| Flask-WTF | CSRF protection |
| Werkzeug | Password hashing |

## Project Structure

```text
FinTrack/
│
├── app.py
├── models.py
├── requirements.txt
├── config.py
│
├── templates/
│   ├── index.html
│   └── ...
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── instance/
│   └── fintrack.db
│
├── README.md
└── .gitignore
```

*The structure may vary depending on the final organization of the project files.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/FinTrack.git
cd FinTrack
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Configure the Flask secret key and any required database settings in your environment or configuration file.

Never commit passwords, secret keys, or other credentials to GitHub.

### 6. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

Register a new account to start using FinTrack.

## Database

FinTrack uses SQLAlchemy to manage its database records.

The main database entities include:

- **User:** Stores account and authentication information.
- **Transaction:** Stores income and expense records associated with each user.
- **Budget:** Stores monthly spending limits for different categories.

SQLite is used for local development. PostgreSQL can be configured for deployment.

## Security

The application includes:

- Password hashing
- Session-based authentication
- User-specific data access
- CSRF protection for state-changing requests
- Login protection for authenticated features

## Future Enhancements

- Recurring transaction support
- Financial goal tracking
- Email notifications for budget limits
- Improved mobile interface
- Cloud deployment
- PDF financial report generation
- Advanced spending analysis

## Project Purpose

FinTrack was developed as an internship project to apply full-stack web development concepts, backend programming, database management, authentication, data visualization, and financial record management in a practical application.

## Author

**Project Name:** FinTrack – Personal Finance Manager  
**Project Type:** Internship Project  
**Developer:** [Your Name]

---

*FinTrack helps users keep track of their money, understand their spending, and make more informed financial decisions.*
