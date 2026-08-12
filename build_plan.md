# Library Management System — Complete Build Plan

## 1. Project Overview

Build a full-stack **Library Management System** using:

* HTML5
* CSS3
* JavaScript
* Python
* Django
* SQLite
* Sublime Text

The application should allow an administrator to manage the complete library while normal users can view books, check availability, see their borrowed books, and track returned books.

The system should have a clean, responsive web interface and a proper Django backend with SQLite database storage.

---

# 2. Main Objectives

The system must provide:

1. Admin authentication
2. User authentication
3. Role-based access
4. Admin dashboard
5. Book management
6. Member/user management
7. Book issuing
8. Book returning
9. Borrowing history
10. Book availability tracking
11. Search and filtering
12. Dashboard statistics
13. Automatic due-date tracking
14. Overdue-book identification
15. Responsive UI
16. Proper validation and error handling

---

# 3. User Roles

## 3.1 Admin

Admin has complete access to the library system.

Admin can:

* Login
* Logout
* View dashboard
* Add books
* Edit books
* Delete books
* View all books
* Search books
* Filter books
* View all registered users
* Add users
* Edit users
* Disable users
* Issue books
* Process returned books
* View currently borrowed books
* View overdue books
* View complete borrowing history
* View library statistics

Admin-only pages must not be accessible to normal users.

---

## 3.2 Library User / Student

Normal users have limited access.

Users can:

* Login
* Logout
* View available books
* Search books
* View book details
* See their borrowed books
* See their returned books
* See due dates
* See overdue status
* View their borrowing history
* View their profile

Users cannot:

* Add books
* Edit books
* Delete books
* Manage other users
* Issue books manually
* Modify borrowing records
* Access admin dashboard

---

# 4. Application Structure

Create the Django project:

```text
library_management/
```

Suggested structure:

```text
library_management/
│
├── manage.py
│
├── library_management/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── library/
│   ├── migrations/
│   ├── templates/
│   │   └── library/
│   │       ├── base.html
│   │       ├── home.html
│   │       ├── login.html
│   │       ├── dashboard.html
│   │       ├── books.html
│   │       ├── book_detail.html
│   │       ├── add_book.html
│   │       ├── edit_book.html
│   │       ├── users.html
│   │       ├── user_detail.html
│   │       ├── issue_book.html
│   │       ├── return_book.html
│   │       ├── borrowed_books.html
│   │       ├── returned_books.html
│   │       ├── overdue_books.html
│   │       ├── history.html
│   │       └── profile.html
│   │
│   ├── static/
│   │   └── library/
│   │       ├── css/
│   │       │   └── style.css
│   │       └── js/
│   │           └── script.js
│   │
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── tests.py
│
└── db.sqlite3
```

---

# 5. Stage 1 — Environment Setup

## Tasks

* [ ] Verify Python installation
* [ ] Verify pip installation
* [ ] Create project folder
* [ ] Open project in Sublime Text
* [ ] Create Python virtual environment
* [ ] Activate virtual environment
* [ ] Install Django
* [ ] Create Django project
* [ ] Create `library` application
* [ ] Configure SQLite
* [ ] Run initial migrations
* [ ] Create superuser
* [ ] Start Django development server
* [ ] Verify Django admin works

Expected result:

```text
http://127.0.0.1:8000/
```

and:

```text
http://127.0.0.1:8000/admin/
```

---

# 6. Stage 2 — Database Design

Use SQLite as the primary database.

Create the following core entities:

## 6.1 Book

Fields:

```text
Book
-------------------------
id
title
author
isbn
category
publisher
publication_year
description
total_copies
available_copies
shelf_location
cover_image
created_at
updated_at
```

Rules:

* `title` is required
* `author` is required
* `ISBN` should be unique where provided
* `total_copies` cannot be negative
* `available_copies` cannot be negative
* `available_copies` cannot exceed `total_copies`

---

# 7. Stage 3 — User System

Use Django's built-in authentication system.

Users should have:

```text
username
first_name
last_name
email
password
is_staff
is_active
```

Use Django's authentication instead of creating an insecure custom password system.

Roles:

```text
Admin
User
```

Admin identification can use:

```text
is_staff = True
```

Normal users:

```text
is_staff = False
```

---

# 8. Stage 4 — Library Member Profile

Create a profile model if additional library information is required.

Suggested fields:

```text
MemberProfile
-------------------------
id
user
phone
address
student_id
department
joined_date
```

Relationship:

```text
User 1 ---- 1 MemberProfile
```

---

# 9. Stage 5 — Borrowing / Transaction Model

Create a model to track every book issue and return.

Suggested model:

```text
BorrowRecord
-------------------------
id
book
user
issued_date
due_date
returned_date
status
```

Status values:

```text
BORROWED
RETURNED
OVERDUE
```

Relationships:

```text
User 1 ---- many BorrowRecord
Book 1 ---- many BorrowRecord
```

This model is extremely important because it provides the complete borrowing history.

---

# 10. Stage 6 — Database Relationships

Implement:

```text
User
 │
 ├── MemberProfile
 │
 └── BorrowRecord
          │
          └── Book
```

A single user can borrow many books.

A single book can be borrowed many times over its lifetime.

Each borrowing event should create one `BorrowRecord`.

---

# 11. Stage 7 — Authentication

Create:

```text
/login/
/logout/
```

Login page should contain:

* Username
* Password
* Login button
* Error message
* Link to home page

After login:

### Admin

Redirect to:

```text
/dashboard/
```

### Normal User

Redirect to:

```text
/books/
```

Protect authenticated pages using Django authentication decorators/mixins.

---

# 12. Stage 8 — Authorization

Implement strict role-based access.

Admin-only pages:

```text
/dashboard/
books/add/
/books/<id>/edit/
/books/<id>/delete/
/users/
/issue/
/return/
```

Normal users must receive:

```text
403 Forbidden
```

or a safe redirect when trying to access admin-only functionality.

Do not rely only on hiding buttons in HTML.

Authorization must also be enforced in Django views.

---

# 13. Stage 9 — Base UI

Create a common `base.html`.

Navigation should change according to user role.

## Logged-out navigation

```text
Home
Books
Login
```

## Normal user navigation

```text
Home
Books
My Borrowed Books
My Returned Books
My History
Profile
Logout
```

## Admin navigation

```text
Dashboard
Books
Add Book
Users
Issue Book
Return Book
Borrowed Books
Returned Books
Overdue Books
History
Logout
```

Create reusable:

* Navbar
* Sidebar
* Footer
* Alert messages
* Cards
* Tables
* Buttons
* Forms
* Modal confirmations

---

# 14. Stage 10 — Home Page

Create a professional landing page.

Sections:

1. Header
2. Hero section
3. Library introduction
4. Search books
5. Featured books
6. Library statistics
7. Features
8. Footer

Example statistics:

```text
Total Books
Available Books
Registered Members
Books Currently Borrowed
```

---

# 15. Stage 11 — Admin Dashboard

Admin dashboard should be the main control center.

Display cards:

```text
Total Books
Available Books
Issued Books
Returned Books
Registered Users
Overdue Books
```

Dashboard sections:

### Book Statistics

* Total books
* Available copies
* Issued copies

### Borrowing Statistics

* Currently borrowed
* Returned
* Overdue

### Recent Activity

Display:

```text
User
Book
Action
Date
Status
```

Example:

```text
John borrowed Python Programming
12 Aug 2026
Borrowed
```

---

# 16. Stage 12 — Book Management

Admin CRUD functionality.

## Create

Admin can add:

```text
Title
Author
ISBN
Category
Publisher
Publication Year
Description
Total Copies
Shelf Location
Cover Image
```

## Read

Admin can view all books.

## Update

Admin can edit book information.

## Delete

Admin can delete books.

Do not allow deletion if a book currently has active borrowing records unless a safe business rule is implemented.

---

# 17. Stage 13 — Books Listing Page

Create:

```text
/books/
```

Display books in cards or table format.

Each book should show:

```text
Cover
Title
Author
Category
ISBN
Available Copies
Status
View Details
```

Status:

```text
Available
Unavailable
```

---

# 18. Stage 14 — Book Search

Implement search using Django ORM.

Search fields:

```text
Title
Author
ISBN
Category
```

Example:

```text
Search: Python
```

Results:

```text
Python Programming
Python Crash Course
Learning Python
```

Use GET parameters for search.

Example:

```text
/books/?q=python
```

---

# 19. Stage 15 — Book Filtering

Add filters:

```text
Category
Author
Availability
Publication Year
```

Allow combinations of filters.

Example:

```text
Category = Programming
Availability = Available
```

---

# 20. Stage 16 — Book Details

Create:

```text
/books/<id>/
```

Show:

```text
Book Cover
Title
Author
ISBN
Publisher
Publication Year
Category
Description
Shelf Location
Total Copies
Available Copies
Availability Status
```

For logged-in users:

```text
Borrowed by you?
Due date?
```

---

# 21. Stage 17 — Issue Book Workflow

Admin-only feature.

URL:

```text
/issue/
```

Process:

```text
Step 1 → Select User
Step 2 → Select Book
Step 3 → Check Availability
Step 4 → Set Due Date
Step 5 → Confirm Issue
Step 6 → Create BorrowRecord
Step 7 → Reduce available_copies
Step 8 → Show Success Message
```

Example:

```text
User: Rahul
Book: Python Programming
Issue Date: 12 Aug 2026
Due Date: 26 Aug 2026
```

After issuing:

```text
available_copies = available_copies - 1
```

---

# 22. Stage 18 — Issue Validation

Before issuing:

* [ ] User must exist
* [ ] User must be active
* [ ] Book must exist
* [ ] Book must have available copies
* [ ] User should not exceed maximum borrowing limit
* [ ] Duplicate active borrowing should be prevented if required
* [ ] Due date must be valid

Never allow:

```text
available_copies < 0
```

---

# 23. Stage 19 — Return Book Workflow

Admin-only feature.

Process:

```text
Step 1 → Find active borrowing record
Step 2 → Select record
Step 3 → Display user
Step 4 → Display book
Step 5 → Display issue date
Step 6 → Display due date
Step 7 → Confirm return
Step 8 → Set returned_date
Step 9 → Change status to RETURNED
Step 10 → Increase available_copies
Step 11 → Display success message
```

After return:

```text
available_copies = available_copies + 1
```

---

# 24. Stage 20 — Due Date Management

Each borrowing record should have:

```text
issued_date
due_date
returned_date
```

Default borrowing period can be:

```text
14 days
```

The administrator should be able to configure this later if required.

---

# 25. Stage 21 — Overdue Books

A book becomes overdue when:

```text
current_date > due_date
```

and:

```text
returned_date IS NULL
```

Display overdue books separately.

Example:

```text
User
Book
Issued Date
Due Date
Days Overdue
Status
```

Calculate:

```text
days_overdue = today - due_date
```

Do not permanently change the database status merely because the date passed unless that behavior is intentionally implemented.

Prefer calculating overdue status dynamically.

---

# 26. Stage 22 — Borrowed Books

Create:

```text
/borrowed/
```

Admin sees all active borrowings.

Normal user sees only their own active borrowings.

Display:

```text
Book
User
Issued Date
Due Date
Status
```

---

# 27. Stage 23 — Returned Books

Create:

```text
/returned/
```

Display:

```text
Book
User
Issued Date
Due Date
Returned Date
Status
```

Admin sees all records.

Normal users see their own returned records.

---

# 28. Stage 24 — Borrowing History

Create:

```text
/history/
```

Show every transaction.

Example:

```text
User | Book | Issued | Due | Returned | Status
```

Allow filtering by:

```text
User
Book
Date
Status
```

---

# 29. Stage 25 — User Management

Admin-only.

Create:

```text
/users/
```

Display:

```text
Name
Username
Email
Role
Joined Date
Status
Books Borrowed
```

Admin actions:

```text
View User
Edit User
Activate User
Deactivate User
```

Avoid directly deleting users if they have borrowing history.

Prefer deactivation:

```text
is_active = False
```

---

# 30. Stage 26 — User Profile

Create:

```text
/profile/
```

Display:

```text
Name
Username
Email
Phone
Student ID
Department
Joined Date
```

Display personal statistics:

```text
Total Books Borrowed
Currently Borrowed
Returned
Overdue
```

---

# 31. Stage 27 — My Borrowed Books

For normal users:

```text
/my-books/
```

Display:

```text
Book
Issued Date
Due Date
Status
Days Remaining
```

Use visual indicators:

```text
Safe
Due Soon
Overdue
```

---

# 32. Stage 28 — My History

Users should see only their own transactions.

Never expose another user's borrowing history.

Query using:

```text
request.user
```

---

# 33. Stage 29 — JavaScript Features

Use JavaScript for frontend enhancement.

Implement:

* [ ] Delete confirmation
* [ ] Return confirmation
* [ ] Issue confirmation
* [ ] Form validation
* [ ] Search interaction
* [ ] Filter interaction
* [ ] Mobile menu
* [ ] Alert auto-dismiss
* [ ] Password visibility toggle
* [ ] Dashboard interactions
* [ ] Optional live search

Do not move security logic into JavaScript.

Django must remain responsible for validation and authorization.

---

# 34. Stage 30 — CSS/UI Design

Create a modern library dashboard.

Design requirements:

* Responsive
* Clean typography
* Consistent spacing
* Cards
* Tables
* Buttons
* Forms
* Navigation
* Sidebar
* Mobile layout

Responsive breakpoints:

```text
Desktop
Tablet
Mobile
```

Ensure:

```text
375px
768px
1024px
1440px
```

layouts work properly.

---

# 35. Stage 31 — Status System

Use consistent status badges.

Book:

```text
AVAILABLE
UNAVAILABLE
```

Borrow:

```text
BORROWED
RETURNED
OVERDUE
```

User:

```text
ACTIVE
INACTIVE
```

---

# 36. Stage 32 — Error Handling

Implement proper error handling for:

* Invalid login
* Invalid book ID
* Missing book
* Missing user
* No available copies
* Invalid due date
* Unauthorized access
* Invalid form submission
* Duplicate ISBN
* Database errors
* Invalid borrowing record
* Returning an already returned book

Use Django messages for user-friendly notifications.

---

# 37. Stage 33 — Security

Implement:

* Django authentication
* Password hashing through Django
* CSRF protection
* Login-required protection
* Admin-only authorization
* POST requests for state-changing operations
* Django ORM instead of raw SQL where possible
* Form validation
* Safe redirects
* Permission checks inside views
* No passwords stored manually
* No sensitive data exposed in templates

Never trust frontend-only permission checks.

---

# 38. Stage 34 — Django Admin

Register models in:

```text
admin.py
```

Admin should provide useful management screens for:

```text
Books
Borrow Records
Member Profiles
Users
```

Customize:

* List display
* Search
* Filters
* Ordering

---

# 39. Stage 35 — Django Forms

Create forms for:

```text
BookForm
UserForm
MemberProfileForm
IssueBookForm
ReturnBookForm
```

Use Django Forms/ModelForms for validation.

Avoid putting all validation only in JavaScript.

---

# 40. Stage 36 — URL Design

Suggested URL structure:

```text
/
 /login/
 /logout/
 /books/
 /books/<id>/
 /dashboard/
 /books/add/
 /books/<id>/edit/
 /books/<id>/delete/
 /users/
 /users/<id>/
 /issue/
 /return/
 /borrowed/
 /returned/
 /overdue/
 /history/
 /profile/
 /my-books/
```

Use named URL patterns.

Example:

```text
home
login
logout
dashboard
book_list
book_detail
book_create
book_update
book_delete
user_list
issue_book
return_book
borrowed_books
returned_books
overdue_books
history
profile
my_books
```

---

# 41. Stage 37 — Views Design

Create views for:

### Public

```text
home
book_list
book_detail
login
```

### Authenticated

```text
profile
my_books
my_history
```

### Admin

```text
dashboard
book_create
book_update
book_delete
user_list
user_detail
issue_book
return_book
borrowed_books
returned_books
overdue_books
all_history
```

Keep business logic clean and avoid duplicating code.

---

# 42. Stage 38 — Business Rules

Implement the following rules.

## Rule 1 — Issue

When a book is issued:

```text
available_copies -= 1
```

Create a BorrowRecord.

---

## Rule 2 — Return

When a book is returned:

```text
available_copies += 1
```

Update BorrowRecord.

---

## Rule 3 — Cannot Issue Unavailable Book

If:

```text
available_copies == 0
```

do not allow issuing.

---

## Rule 4 — Cannot Return Twice

If:

```text
returned_date != NULL
```

do not process another return.

---

## Rule 5 — Available Copies Limit

Always maintain:

```text
0 <= available_copies <= total_copies
```

---

## Rule 6 — User Isolation

Normal users can access only their own borrowing information.

---

## Rule 7 — Admin Access

Only staff/admin users can manage books, users, issuing and returning.

---

# 43. Stage 39 — Dashboard Calculations

Calculate:

```text
total_books
total_available_copies
total_issued_books
total_users
total_returned_books
total_overdue_books
```

Also calculate:

```text
books_added_recently
recent_transactions
most_borrowed_books
```

Optional:

```text
books_by_category
monthly_borrowing_statistics
```

---

# 44. Stage 40 — Charts

Use JavaScript or a chart library if desired.

Possible charts:

### Books by Category

```text
Category → Number of Books
```

### Borrowing Activity

```text
Month → Number of Borrowings
```

### Book Status

```text
Available
Borrowed
```

Keep charts optional; the core library functionality must work without them.

---

# 45. Stage 41 — Search and Pagination

Implement pagination for:

```text
Books
Users
Borrowing History
Transactions
```

Example:

```text
Previous | 1 | 2 | 3 | Next
```

Avoid loading hundreds/thousands of records on a single page.

---

# 46. Stage 42 — Empty States

Create useful messages.

Examples:

```text
No books found.
```

```text
You have no borrowed books.
```

```text
No overdue books.
```

```text
No borrowing history available.
```

---

# 47. Stage 43 — Confirmation Messages

Examples:

After adding:

```text
Book added successfully.
```

After editing:

```text
Book updated successfully.
```

After issuing:

```text
Book issued successfully.
```

After returning:

```text
Book returned successfully.
```

After deleting:

```text
Book deleted successfully.
```

---

# 48. Stage 44 — Testing

Test authentication:

* [ ] Valid login
* [ ] Invalid login
* [ ] Logout
* [ ] Unauthorized page access

Test books:

* [ ] Add book
* [ ] Edit book
* [ ] Delete book
* [ ] Search book
* [ ] Filter book
* [ ] View book details

Test issuing:

* [ ] Issue available book
* [ ] Try issuing unavailable book
* [ ] Verify available copies decrease
* [ ] Verify borrowing record is created

Test returning:

* [ ] Return borrowed book
* [ ] Verify available copies increase
* [ ] Verify returned date
* [ ] Prevent duplicate return

Test overdue:

* [ ] Due date calculation
* [ ] Overdue detection
* [ ] Days overdue calculation

Test users:

* [ ] Admin access
* [ ] Normal user access
* [ ] User isolation
* [ ] Activate/deactivate user

---

# 49. Stage 45 — Security Testing

Verify that a normal user cannot manually enter:

```text
/dashboard/
```

or:

```text
/books/add/
```

or:

```text
/users/
```

or:

```text
/issue/
```

or:

```text
/return/
```

into the browser and gain access.

Also verify:

* [ ] CSRF protection works
* [ ] POST operations require CSRF
* [ ] Users cannot edit another user's records
* [ ] Users cannot manipulate book availability
* [ ] Users cannot modify borrowing records

---

# 50. Stage 46 — UI Testing

Test on:

```text
Desktop
Laptop
Tablet
Mobile
```

Check:

* [ ] Navbar
* [ ] Sidebar
* [ ] Cards
* [ ] Tables
* [ ] Forms
* [ ] Buttons
* [ ] Alerts
* [ ] Search
* [ ] Filters
* [ ] Dashboard
* [ ] Login
* [ ] Book pages

---

# 51. Stage 47 — Final Project Workflow

The complete system workflow should be:

```text
START
  ↓
Home Page
  ↓
Login
  ↓
Check User Role
  ↓
 ┌───────────────────────┐
 │                       │
Admin                  User
 │                       │
 ↓                       ↓
Dashboard              Books
 │                       │
 ├── Books              Search
 │    │                   │
 │    ├── Add             ↓
 │    ├── Edit          Details
 │    └── Delete          │
 │                         ↓
 ├── Users             My Books
 │                         │
 ├── Issue Book            ↓
 │                     My History
 ├── Return Book
 │
 ├── Borrowed Books
 │
 ├── Returned Books
 │
 ├── Overdue Books
 │
 └── History
```

---

# 52. Stage 48 — Development Order

Do not build everything simultaneously.

Build in this exact order:

```text
1. Django setup
2. SQLite configuration
3. Models
4. Migrations
5. Django admin
6. Authentication
7. Base template
8. CSS
9. Book CRUD
10. Book listing
11. Search
12. Filtering
13. User management
14. BorrowRecord
15. Issue workflow
16. Return workflow
17. Overdue system
18. Borrowing history
19. User dashboard/profile
20. Admin dashboard
21. JavaScript enhancements
22. Pagination
23. Charts
24. Error handling
25. Security checks
26. Testing
27. Responsive design
28. Final cleanup
```

---

# 53. Stage 49 — Recommended MVP

First make the following features work completely:

```text
Login
↓
Admin Dashboard
↓
Add Book
↓
View Books
↓
Edit Book
↓
Delete Book
↓
Create Users
↓
Issue Book
↓
Return Book
↓
Track Borrowing
↓
Track Returned Books
↓
Track Overdue Books
```

Only after this works should advanced features be added.

---

# 54. Stage 50 — Advanced Features

After completing the core system, optionally add:

* [ ] Book cover upload
* [ ] Book categories
* [ ] Author management
* [ ] ISBN validation
* [ ] QR code for books
* [ ] Barcode generation
* [ ] Email due-date reminders
* [ ] Fine calculation
* [ ] Export borrowing history to CSV
* [ ] Export reports to PDF
* [ ] Advanced dashboard charts
* [ ] Dark mode
* [ ] AJAX search
* [ ] AJAX filtering
* [ ] REST API
* [ ] Django REST Framework
* [ ] PostgreSQL for production
* [ ] Cloud deployment

Do not add these until the core project is stable.

---

# 55. Fine Calculation — Optional

If implemented later:

```text
fine = overdue_days × daily_fine
```

Example:

```text
Daily Fine = ₹5
Overdue = 4 days

Fine = ₹20
```

Add to BorrowRecord:

```text
fine_amount
```

---

# 56. Optional Notification System

Dashboard can display:

```text
3 books are overdue
5 books are due soon
2 books have low availability
```

Notification examples:

```text
Python Programming is overdue.
```

```text
Database Systems is due in 2 days.
```

---

# 57. Final Database Concept

Final core database:

```text
AUTH_USER
     │
     ├──────────────┐
     │              │
     ↓              ↓
MEMBER_PROFILE   BORROW_RECORD
                     │
                     ↓
                   BOOK
```

Main tables:

```text
auth_user
library_book
library_memberprofile
library_borrowrecord
```

---

# 58. Final Feature Checklist

## Authentication

* [ ] Login
* [ ] Logout
* [ ] Admin role
* [ ] User role
* [ ] Access protection

## Books

* [ ] Add
* [ ] View
* [ ] Edit
* [ ] Delete
* [ ] Search
* [ ] Filter
* [ ] Details
* [ ] Availability

## Users

* [ ] View users
* [ ] View user details
* [ ] Activate/deactivate
* [ ] User profile

## Borrowing

* [ ] Issue book
* [ ] Return book
* [ ] Due date
* [ ] Overdue detection
* [ ] Borrowing history

## Dashboard

* [ ] Total books
* [ ] Available books
* [ ] Issued books
* [ ] Returned books
* [ ] Users
* [ ] Overdue books
* [ ] Recent activity

## Frontend

* [ ] Responsive design
* [ ] Navigation
* [ ] Sidebar
* [ ] Cards
* [ ] Tables
* [ ] Forms
* [ ] Alerts
* [ ] JavaScript interactions

## Security

* [ ] Authentication
* [ ] Authorization
* [ ] CSRF
* [ ] Validation
* [ ] User data isolation
* [ ] Admin-only operations

## Testing

* [ ] Authentication testing
* [ ] CRUD testing
* [ ] Issue testing
* [ ] Return testing
* [ ] Overdue testing
* [ ] Permission testing
* [ ] Responsive testing

---

# 59. Final Definition of Done

The project is considered complete only when:

1. Admin can login.
2. Normal users can login.
3. Admin dashboard works.
4. Admin can add books.
5. Admin can edit books.
6. Admin can delete books safely.
7. Users can view books.
8. Users can search books.
9. Users can filter books.
10. Admin can issue books.
11. Available copies automatically decrease.
12. Admin can return books.
13. Available copies automatically increase.
14. Borrowing records are stored.
15. Returned records are stored.
16. Overdue books are detected.
17. Users can see their own borrowing history.
18. Admin can see all borrowing history.
19. Normal users cannot access admin functionality.
20. All important forms are validated.
21. The application is responsive.
22. The SQLite database correctly stores all data.
23. No critical errors remain.
24. The application can be run from a clean environment using documented setup instructions.

---

# 60. Antigravity Implementation Instructions

When implementing this project:

1. Follow the stages sequentially.
2. Do not skip database design.
3. Use Django ORM.
4. Use Django's built-in authentication.
5. Use Django Forms/ModelForms for validation.
6. Keep HTML, CSS, JavaScript and Python code organized.
7. Do not put all application logic inside one file.
8. Keep templates separate from static files.
9. Use reusable templates and components.
10. Use named URL patterns.
11. Protect admin-only views on the backend.
12. Do not depend only on frontend JavaScript for security.
13. Maintain database consistency when issuing and returning books.
14. Validate all user input.
15. Add migrations whenever models change.
16. Test every major feature before moving to the next stage.
17. Do not implement advanced features before the MVP is stable.
18. Keep the UI professional and responsive.
19. Use clear Django naming conventions.
20. Keep the project easy to understand for a beginner/intermediate developer.

---

# 61. Final Technology Stack

```text
Frontend
HTML5
CSS3
JavaScript

Backend
Python
Django

Database
SQLite

Editor
Sublime Text

Architecture
Django MVT

Authentication
Django Authentication

ORM
Django ORM
```

---

# 62. Expected Final Application

The completed application should feel like a real-world library management platform.

Admin should be able to control:

```text
Books
Users
Issuing
Returns
Borrowing
Overdue Books
Reports
Dashboard
```

Users should be able to:

```text
Browse Books
Search Books
View Details
See Borrowed Books
See Due Dates
See Returned Books
See History
Manage Profile
```

The system should maintain accurate relationships between:

```text
Users
Books
Borrowing Records
Returns
Availability
Due Dates
```

The final result should be a clean, secure, responsive Django Library Management System suitable for a portfolio project.
