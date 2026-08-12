# 📚 Library Management System

A full-stack **Library Management System** built using **Python, Django, SQLite, HTML, CSS, and JavaScript**.

The system provides a role-based platform where administrators can manage books, users, borrowing, returns, and overdue books, while library users can browse books and track their own borrowing history.

---

## 🚀 Features

### 👨‍💼 Admin

* Secure admin login
* Admin dashboard
* Add new books
* Edit book details
* Delete books
* View all books
* Search and filter books
* Manage library users
* Issue books to users
* Process returned books
* Track currently borrowed books
* Track returned books
* Track overdue books
* View complete borrowing history
* View library statistics
* Manage active/inactive users

### 👤 Library User

* Secure user login
* Browse available books
* Search books
* Filter books
* View book details
* View currently borrowed books
* View due dates
* View overdue status
* View returned books
* View personal borrowing history
* View profile information

---

## 🔐 Role-Based Access

The application provides different permissions based on the user's role.

### Admin

```text
Dashboard
Books Management
User Management
Issue Books
Return Books
Borrowing History
Overdue Books
Reports
```

### Library User

```text
Books
Book Details
My Borrowed Books
My Returned Books
My History
My Profile
```

Normal users cannot access administrator functionality.

---

## 🛠️ Technology Stack

### Frontend

* HTML5
* CSS3
* JavaScript

### Backend

* Python
* Django

### Database

* SQLite for development
* PostgreSQL can be used for production deployment

### Development Tools

* Sublime Text
* Git
* GitHub

---

## 🏗️ Project Architecture

```text
User
  ↓
HTML / CSS / JavaScript
  ↓
Django Views
  ↓
Django ORM
  ↓
Database
  ↓
SQLite / PostgreSQL
```

The project follows the Django **MVT (Model-View-Template)** architecture.

---

## 📂 Project Structure

```text
library-management-system/
│
├── manage.py
├── README.md
├── buildplan.md
├── requirements.txt
├── .gitignore
│
├── library_management/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
└── library/
    ├── migrations/
    ├── templates/
    │   └── library/
    │       ├── base.html
    │       ├── home.html
    │       ├── login.html
    │       ├── dashboard.html
    │       ├── books.html
    │       ├── book_detail.html
    │       ├── add_book.html
    │       ├── edit_book.html
    │       ├── users.html
    │       ├── issue_book.html
    │       ├── return_book.html
    │       ├── borrowed_books.html
    │       ├── returned_books.html
    │       ├── overdue_books.html
    │       ├── history.html
    │       └── profile.html
    │
    ├── static/
    │   └── library/
    │       ├── css/
    │       │   └── style.css
    │       └── js/
    │           └── script.js
    │
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── urls.py
    ├── views.py
    └── tests.py
```

---

# 📖 Core Modules

## 1. Authentication

The project uses Django's built-in authentication system.

Users can:

* Login
* Logout
* Access role-specific pages
* Maintain secure sessions

---

## 2. Book Management

Administrators can perform complete CRUD operations.

```text
Create → Read → Update → Delete
```

Book information includes:

```text
Title
Author
ISBN
Category
Publisher
Publication Year
Description
Total Copies
Available Copies
Shelf Location
```

---

## 3. Book Issuing

When an administrator issues a book:

```text
User selected
      ↓
Book selected
      ↓
Availability checked
      ↓
Due date assigned
      ↓
Borrow record created
      ↓
Available copies decreased
```

---

## 4. Book Returning

When a book is returned:

```text
Borrow record selected
      ↓
Return confirmed
      ↓
Returned date recorded
      ↓
Status updated
      ↓
Available copies increased
```

---

## 5. Overdue Tracking

The system checks the due date of active borrowing records.

A book is considered overdue when:

```text
Current Date > Due Date
```

and the book has not yet been returned.

The system can display:

```text
Book
User
Issue Date
Due Date
Days Overdue
Status
```

---

# 🗄️ Database Design

The main entities are:

```text
User
   │
   ├── MemberProfile
   │
   └── BorrowRecord
           │
           └── Book
```

### Book

Stores information about books and their availability.

### MemberProfile

Stores additional library member information.

### BorrowRecord

Stores every book issue and return transaction.

---

# ⚙️ Business Rules

### Book Issue

```text
available_copies = available_copies - 1
```

### Book Return

```text
available_copies = available_copies + 1
```

### Availability

```text
0 <= available_copies <= total_copies
```

### Overdue

```text
Current Date > Due Date
```

### Access Control

Only administrators can:

```text
Add books
Edit books
Delete books
Manage users
Issue books
Return books
View all transactions
```

---

# 💻 Local Installation

## 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/library-management-system.git
```

Move into the project:

```bash
cd library-management-system
```

---

## 2. Create a virtual environment

### Windows

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Apply migrations

```bash
python manage.py migrate
```

---

## 5. Create an admin account

```bash
python manage.py createsuperuser
```

Follow the prompts to create the administrator account.

---

## 6. Run the development server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

Django admin:

```text
http://127.0.0.1:8000/admin/
```

---

# 🧪 Testing

The project should be tested for:

### Authentication

* Valid login
* Invalid login
* Logout
* Unauthorized access

### Books

* Add book
* Edit book
* Delete book
* Search
* Filter
* View details

### Borrowing

* Issue available book
* Prevent issuing unavailable book
* Return book
* Prevent duplicate return
* Update available copies

### Users

* Admin access
* Normal user access
* User data isolation
* Activate/deactivate users

### Overdue

* Due date calculation
* Overdue detection
* Days overdue calculation

---

# 📱 Responsive Design

The interface is designed to work across:

```text
Desktop
Laptop
Tablet
Mobile
```

Target breakpoints include:

```text
375px
768px
1024px
1440px
```

---

# 🔒 Security

The project uses Django's security features including:

* Django authentication
* Password hashing
* CSRF protection
* Login-required views
* Role-based authorization
* Django ORM
* Form validation
* Backend permission checks

Sensitive credentials should be stored using environment variables in production.

---

# 📊 Future Improvements

Possible future features include:

* 📧 Email due-date reminders
* 💰 Fine calculation
* 📱 QR code integration
* 🏷️ Barcode generation
* 📄 PDF reports
* 📊 Advanced analytics
* 📈 Dashboard charts
* 🔎 AJAX live search
* 🔔 Notification system
* 📤 CSV export
* 🌐 REST API
* ☁️ Cloud deployment
* 🗃️ PostgreSQL production database

---

# 🌐 Deployment

The application can be deployed using a Django-compatible hosting platform.

Recommended production architecture:

```text
Django
   ↓
PostgreSQL
   ↓
Cloud Hosting
   ↓
Public Website
```

---

# 📸 Screenshots

Add screenshots of the application here after completing the project.

Example:

```text
## Dashboard

![Admin Dashboard](screenshots/dashboard.png)

## Books

![Books Page](screenshots/books.png)

## Issue Book

![Issue Book](screenshots/issue-book.png)
```

---

# 🎯 Project Goals

This project demonstrates practical knowledge of:

* Python
* Django
* HTML
* CSS
* JavaScript
* SQLite
* Database relationships
* Django ORM
* CRUD operations
* Authentication
* Authorization
* Form validation
* Role-based access control
* Backend development
* Responsive UI
* Git and GitHub

---

# 👩‍💻 Author

**Tusheta Raman**

B.Tech — Electronics and Communication Engineering

Full-Stack Web Developer

---

# ⭐ Project Status

```text
🚧 Under Development
```

The project is being developed incrementally with additional features and improvements planned.

---

## 📄 License

This project is created for educational, portfolio, and demonstration purposes.
