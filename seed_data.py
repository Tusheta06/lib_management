"""
Seed script for the LibCentral Library Management System.
Run with: python seed_data.py
Creates admin, sample members, books, and borrow records.
"""
import os
import sys
import django
from datetime import date, timedelta

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'library_management.settings')
django.setup()

from django.contrib.auth.models import User
from library.models import Book, MemberProfile, BorrowRecord
from django.utils import timezone

print("🌱 Seeding LibCentral database...")

# ── Admin user ─────────────────────────────────────────────────────────────────
admin, created = User.objects.get_or_create(username='admin')
if created:
    admin.set_password('admin123')
    admin.is_staff = True
    admin.is_superuser = True
    admin.first_name = 'Library'
    admin.last_name = 'Administrator'
    admin.email = 'admin@libcentral.edu'
    admin.save()
    MemberProfile.objects.get_or_create(user=admin)
    print("  ✅ Admin user created  →  admin / admin123")
else:
    print("  ℹ️  Admin user already exists")

# ── Student / Member users ─────────────────────────────────────────────────────
members_data = [
    dict(username='john_doe',  first_name='John',  last_name='Doe',   email='john@uni.edu',   student_id='STU001', department='Computer Science', phone='9876543210'),
    dict(username='rahul_s',   first_name='Rahul', last_name='Sharma',email='rahul@uni.edu',  student_id='STU002', department='Electronics',      phone='9123456780'),
    dict(username='emma_w',    first_name='Emma',  last_name='Wilson',email='emma@uni.edu',   student_id='STU003', department='Information Tech',  phone='9000011111'),
    dict(username='priya_k',   first_name='Priya', last_name='Kumar', email='priya@uni.edu',  student_id='STU004', department='Mathematics',       phone='9333344455'),
]

member_users = []
for m in members_data:
    u, created = User.objects.get_or_create(username=m['username'])
    if created:
        u.set_password('user123')
        u.first_name = m['first_name']
        u.last_name  = m['last_name']
        u.email      = m['email']
        u.is_staff   = False
        u.save()
        MemberProfile.objects.get_or_create(
            user=u,
            defaults=dict(
                student_id=m['student_id'],
                department=m['department'],
                phone=m['phone'],
            )
        )
        print(f"  ✅ Member created  →  {m['username']} / user123")
    else:
        print(f"  ℹ️  Member already exists: {m['username']}")
    member_users.append(u)

# ── Books ──────────────────────────────────────────────────────────────────────
books_data = [
    dict(title='Python Crash Course', author='Eric Matthes', isbn='978-1593279288', category='Programming',
         publisher='No Starch Press', publication_year=2019, total_copies=5, available_copies=5,
         shelf_location='A-01',
         description='A hands-on, project-based introduction to programming using Python.',
         cover_image_url='https://covers.openlibrary.org/b/id/8091016-L.jpg'),

    dict(title='Clean Code', author='Robert C. Martin', isbn='978-0132350884', category='Programming',
         publisher='Prentice Hall', publication_year=2008, total_copies=3, available_copies=3,
         shelf_location='A-02',
         description='A handbook of agile software craftsmanship for writing better code.',
         cover_image_url='https://covers.openlibrary.org/b/id/8432915-L.jpg'),

    dict(title='The Pragmatic Programmer', author='David Thomas & Andrew Hunt', isbn='978-0135957059',
         category='Programming', publisher='Addison-Wesley', publication_year=2019,
         total_copies=2, available_copies=2, shelf_location='A-03',
         description='From journeyman to master — classic advice for software professionals.',
         cover_image_url='https://covers.openlibrary.org/b/id/9253601-L.jpg'),

    dict(title='Introduction to Algorithms', author='Thomas H. Cormen', isbn='978-0262033848',
         category='Mathematics', publisher='MIT Press', publication_year=2009,
         total_copies=4, available_copies=4, shelf_location='B-01',
         description='The comprehensive reference for algorithms used in computing.',
         cover_image_url='https://covers.openlibrary.org/b/id/10521672-L.jpg'),

    dict(title='The Great Gatsby', author='F. Scott Fitzgerald', isbn='978-0743273565',
         category='Fiction', publisher='Scribner', publication_year=1925,
         total_copies=6, available_copies=6, shelf_location='C-01',
         description='A classic American novel set in the Jazz Age exploring the American Dream.',
         cover_image_url='https://covers.openlibrary.org/b/id/8231856-L.jpg'),

    dict(title='A Brief History of Time', author='Stephen Hawking', isbn='978-0553380163',
         category='Science', publisher='Bantam Books', publication_year=1988,
         total_copies=3, available_copies=3, shelf_location='D-01',
         description='From the Big Bang to black holes — Hawking on the nature of the universe.',
         cover_image_url='https://covers.openlibrary.org/b/id/8739161-L.jpg'),

    dict(title='Sapiens: A Brief History of Humankind', author='Yuval Noah Harari', isbn='978-0062316097',
         category='History', publisher='Harper', publication_year=2015,
         total_copies=4, available_copies=4, shelf_location='E-01',
         description='A sweeping history of the human species from prehistory to modernity.',
         cover_image_url='https://covers.openlibrary.org/b/id/8739593-L.jpg'),

    dict(title='Django for Beginners', author='William S. Vincent', isbn='978-1735467221',
         category='Programming', publisher='WelcomeToCode', publication_year=2021,
         total_copies=3, available_copies=3, shelf_location='A-04',
         description='Build websites with Python and Django — from zero to deployment.',
         cover_image_url='https://covers.openlibrary.org/b/id/10909950-L.jpg'),

    dict(title='Atomic Habits', author='James Clear', isbn='978-0735211292',
         category='Business', publisher='Avery', publication_year=2018,
         total_copies=5, available_copies=5, shelf_location='F-01',
         description='An easy and proven way to build good habits and break bad ones.',
         cover_image_url='https://covers.openlibrary.org/b/id/10324798-L.jpg'),

    dict(title='Design Patterns', author='Gang of Four', isbn='978-0201633610',
         category='Programming', publisher='Addison-Wesley', publication_year=1994,
         total_copies=2, available_copies=2, shelf_location='A-05',
         description='Elements of reusable object-oriented software — the essential patterns reference.',
         cover_image_url='https://covers.openlibrary.org/b/id/8091024-L.jpg'),

    dict(title='The Selfish Gene', author='Richard Dawkins', isbn='978-0198788607',
         category='Science', publisher='Oxford University Press', publication_year=1976,
         total_copies=3, available_copies=3, shelf_location='D-02',
         description='Dawkins introduces the gene-centric view of evolution.',
         cover_image_url=''),

    dict(title='One Hundred Years of Solitude', author='Gabriel Garcia Marquez', isbn='978-0060883287',
         category='Fiction', publisher='Harper Perennial', publication_year=1967,
         total_copies=4, available_copies=4, shelf_location='C-02',
         description='The Buendía family saga — magical realism at its finest.',
         cover_image_url=''),
]

book_objects = []
for b in books_data:
    obj, created = Book.objects.get_or_create(
        isbn=b['isbn'],
        defaults={k: v for k, v in b.items() if k != 'isbn'}
    )
    book_objects.append(obj)
    if created:
        print(f"  📚 Book added: {b['title']}")
    else:
        print(f"  ℹ️  Book exists: {b['title']}")

# ── Borrow Records ─────────────────────────────────────────────────────────────
today = date.today()

def make_record(user, book, issued_days_ago, due_days, returned_days_ago=None):
    issued = today - timedelta(days=issued_days_ago)
    due    = issued + timedelta(days=due_days)
    returned = None if returned_days_ago is None else today - timedelta(days=returned_days_ago)

    if returned is None and today > due:
        status = BorrowRecord.STATUS_OVERDUE
    elif returned is not None:
        status = BorrowRecord.STATUS_RETURNED
    else:
        status = BorrowRecord.STATUS_BORROWED

    exists = BorrowRecord.objects.filter(user=user, book=book, issued_date=issued).exists()
    if not exists:
        record = BorrowRecord.objects.create(
            user=user, book=book,
            issued_date=issued, due_date=due,
            returned_date=returned, status=status
        )
        # Update available copies
        if returned is None:
            book.available_copies = max(0, book.available_copies - 1)
            book.save()
        return record
    return None

john  = member_users[0]
rahul = member_users[1]
emma  = member_users[2]
priya = member_users[3]

py_book   = book_objects[0]  # Python Crash Course
clean     = book_objects[1]  # Clean Code
algo      = book_objects[3]  # Introduction to Algorithms
gatsby    = book_objects[4]  # The Great Gatsby
brief_h   = book_objects[5]  # Brief History of Time
sapiens   = book_objects[6]  # Sapiens
django_b  = book_objects[7]  # Django for Beginners
habits    = book_objects[8]  # Atomic Habits

# Active loans
make_record(john,  py_book,  5, 14)           # Due in 9 days
make_record(rahul, clean,    3, 14)           # Due in 11 days
make_record(emma,  gatsby,   10, 14)          # Due in 4 days
make_record(priya, algo,     2, 14)           # Due in 12 days

# Overdue loans (issued 20+ days ago, 14-day period → overdue)
make_record(john,  brief_h,  25, 14)          # Overdue by ~11 days
make_record(rahul, sapiens,  20, 14)          # Overdue by ~6 days

# Returned loans (already returned)
make_record(john,  django_b, 30, 14, returned_days_ago=10)   # Returned on time
make_record(emma,  habits,   45, 14, returned_days_ago=28)   # Returned on time
make_record(rahul, py_book,  60, 14, returned_days_ago=45)   # Old return

print("\n✅ Seed data complete!\n")
print("=" * 50)
print("LOGIN CREDENTIALS")
print("=" * 50)
print("  Admin:     admin      / admin123")
print("  Member 1:  john_doe   / user123")
print("  Member 2:  rahul_s    / user123")
print("  Member 3:  emma_w     / user123")
print("  Member 4:  priya_k    / user123")
print("=" * 50)
print("\nStart the server:  python manage.py runserver")
print("Access app at:     http://127.0.0.1:8000/")
