from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.contrib.auth.models import User
from django.db.models import Q, Count, Sum
from django.utils import timezone
from datetime import timedelta, date
from django.core.paginator import Paginator

from .models import Book, MemberProfile, BorrowRecord
from .forms import BookForm, UserRegistrationForm, UserEditForm, IssueBookForm


def admin_required(function):
    actual_decorator = user_passes_test(
        lambda u: u.is_authenticated and u.is_staff,
        login_url='login',
        redirect_field_name=None
    )
    return actual_decorator(function)


# --- PUBLIC & GENERAL VIEWS ---

def home(request):
    total_books = Book.objects.count()
    total_copies = Book.objects.aggregate(total=Sum('total_copies'))['total'] or 0
    available_copies = Book.objects.aggregate(total=Sum('available_copies'))['total'] or 0
    total_members = User.objects.filter(is_active=True).count()
    issued_books = BorrowRecord.objects.filter(returned_date__isnull=True).count()

    featured_books = Book.objects.all().order_by('-created_at')[:6]
    
    context = {
        'total_books': total_books,
        'total_copies': total_copies,
        'available_copies': available_copies,
        'total_members': total_members,
        'issued_books': issued_books,
        'featured_books': featured_books,
    }
    return render(request, 'library/home.html', context)


def login_view(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('dashboard')
        return redirect('book_list')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            if user.is_staff:
                return redirect('dashboard')
            return redirect('book_list')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()

    return render(request, 'library/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('home')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            # Create MemberProfile
            MemberProfile.objects.create(
                user=user,
                phone=form.cleaned_data.get('phone', ''),
                student_id=form.cleaned_data.get('student_id', '') or None,
                department=form.cleaned_data.get('department', ''),
                address=form.cleaned_data.get('address', '')
            )

            login(request, user)
            messages.success(request, "Account created successfully! Welcome to the Library.")
            return redirect('book_list')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = UserRegistrationForm()

    return render(request, 'library/register.html', {'form': form})


def book_list(request):
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()
    availability = request.GET.get('availability', '').strip()

    books = Book.objects.all()

    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(isbn__icontains=query) |
            Q(category__icontains=query)
        )

    if category:
        books = books.filter(category=category)

    if availability == 'available':
        books = books.filter(available_copies__gt=0)
    elif availability == 'unavailable':
        books = books.filter(available_copies=0)

    paginator = Paginator(books, 8) # 8 per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Book.CATEGORY_CHOICES

    context = {
        'books': page_obj,
        'page_obj': page_obj,
        'query': query,
        'selected_category': category,
        'selected_availability': availability,
        'categories': categories,
    }
    return render(request, 'library/books.html', context)


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    
    user_borrow_record = None
    if request.user.is_authenticated:
        user_borrow_record = BorrowRecord.objects.filter(
            book=book,
            user=request.user,
            returned_date__isnull=True
        ).first()

    context = {
        'book': book,
        'user_borrow_record': user_borrow_record
    }
    return render(request, 'library/book_detail.html', context)


# --- AUTHENTICATED USER VIEWS ---

@login_required
def profile_view(request):
    user = request.user
    profile, created = MemberProfile.objects.get_or_create(user=user)

    total_borrowed = BorrowRecord.objects.filter(user=user).count()
    currently_borrowed = BorrowRecord.objects.filter(user=user, returned_date__isnull=True).count()
    returned_count = BorrowRecord.objects.filter(user=user, returned_date__isnull=False).count()
    
    # Check overdue count
    today = timezone.now().date()
    overdue_count = BorrowRecord.objects.filter(
        user=user, 
        returned_date__isnull=True, 
        due_date__lt=today
    ).count()

    context = {
        'profile': profile,
        'total_borrowed': total_borrowed,
        'currently_borrowed': currently_borrowed,
        'returned_count': returned_count,
        'overdue_count': overdue_count,
    }
    return render(request, 'library/profile.html', context)


@login_required
def my_books_view(request):
    today = timezone.now().date()
    active_records = BorrowRecord.objects.filter(
        user=request.user,
        returned_date__isnull=True
    ).order_by('due_date')

    # Update overdue status in real-time
    for record in active_records:
        if today > record.due_date and record.status != BorrowRecord.STATUS_OVERDUE:
            record.status = BorrowRecord.STATUS_OVERDUE
            record.save()

    context = {
        'records': active_records,
        'today': today
    }
    return render(request, 'library/my_books.html', context)


@login_required
def my_history_view(request):
    records = BorrowRecord.objects.filter(user=request.user).order_by('-issued_date')
    
    paginator = Paginator(records, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'records': page_obj,
        'page_obj': page_obj
    }
    return render(request, 'library/my_history.html', context)


# --- ADMIN ONLY VIEWS ---

@admin_required
def dashboard_view(request):
    today = timezone.now().date()

    # Dynamic status refresh
    overdue_qs = BorrowRecord.objects.filter(returned_date__isnull=True, due_date__lt=today)
    overdue_qs.update(status=BorrowRecord.STATUS_OVERDUE)

    total_books = Book.objects.count()
    available_copies = Book.objects.aggregate(total=Sum('available_copies'))['total'] or 0
    issued_books = BorrowRecord.objects.filter(returned_date__isnull=True).count()
    returned_books = BorrowRecord.objects.filter(returned_date__isnull=False).count()
    registered_users = User.objects.count()
    overdue_books = overdue_qs.count()

    recent_activity = BorrowRecord.objects.all().order_by('-issued_date')[:8]

    category_stats = Book.objects.values('category').annotate(total=Count('id')).order_by('-total')

    context = {
        'total_books': total_books,
        'available_copies': available_copies,
        'issued_books': issued_books,
        'returned_books': returned_books,
        'registered_users': registered_users,
        'overdue_books': overdue_books,
        'recent_activity': recent_activity,
        'category_stats': category_stats,
    }
    return render(request, 'library/dashboard.html', context)


@admin_required
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save()
            messages.success(request, f"Book '{book.title}' added successfully!")
            return redirect('book_list')
        else:
            messages.error(request, "Failed to add book. Please fix errors below.")
    else:
        form = BookForm()

    return render(request, 'library/add_book.html', {'form': form})


@admin_required
def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, f"Book '{book.title}' updated successfully!")
            return redirect('book_detail', pk=book.pk)
        else:
            messages.error(request, "Failed to update book. Please fix errors below.")
    else:
        form = BookForm(instance=book)

    return render(request, 'library/edit_book.html', {'form': form, 'book': book})


@admin_required
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    
    # Check if there are active borrowings
    active_borrows = BorrowRecord.objects.filter(book=book, returned_date__isnull=True).exists()
    if active_borrows:
        messages.error(request, f"Cannot delete '{book.title}' because it is currently borrowed by a user!")
        return redirect('book_detail', pk=book.pk)

    if request.method == 'POST':
        title = book.title
        book.delete()
        messages.success(request, f"Book '{title}' deleted successfully.")
        return redirect('book_list')

    return render(request, 'library/confirm_delete.html', {'object': book, 'type': 'book'})


@admin_required
def user_list(request):
    users = User.objects.annotate(
        borrowed_count=Count('borrow_records', filter=Q(borrow_records__returned_date__isnull=True))
    ).order_by('-date_joined')

    paginator = Paginator(users, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'users': page_obj,
        'page_obj': page_obj
    }
    return render(request, 'library/users.html', context)


@admin_required
def user_detail(request, pk):
    target_user = get_object_or_404(User, pk=pk)
    profile, _ = MemberProfile.objects.get_or_create(user=target_user)
    
    active_borrows = BorrowRecord.objects.filter(user=target_user, returned_date__isnull=True)
    history = BorrowRecord.objects.filter(user=target_user).order_by('-issued_date')

    context = {
        'target_user': target_user,
        'profile': profile,
        'active_borrows': active_borrows,
        'history': history,
    }
    return render(request, 'library/user_detail.html', context)


@admin_required
def user_toggle_status(request, pk):
    target_user = get_object_or_404(User, pk=pk)
    if target_user.is_superuser:
        messages.error(request, "Superuser status cannot be changed.")
        return redirect('user_list')

    target_user.is_active = not target_user.is_active
    target_user.save()
    status_str = "activated" if target_user.is_active else "deactivated"
    messages.success(request, f"User {target_user.username} has been {status_str}.")
    return redirect('user_list')


@admin_required
def issue_book(request):
    if request.method == 'POST':
        form = IssueBookForm(request.POST)
        if form.is_valid():
            user = form.cleaned_data['user']
            book = form.cleaned_data['book']
            issued_date = form.cleaned_data['issued_date']
            due_days = form.cleaned_data['due_days']
            due_date = issued_date + timedelta(days=due_days)

            # Create borrowing record
            record = BorrowRecord.objects.create(
                user=user,
                book=book,
                issued_date=issued_date,
                due_date=due_date,
                status=BorrowRecord.STATUS_BORROWED
            )

            # Reduce available copies
            book.available_copies -= 1
            book.save()

            messages.success(request, f"Successfully issued '{book.title}' to {user.username}. Due on {due_date.strftime('%b %d, %Y')}.")
            return redirect('borrowed_books')
        else:
            messages.error(request, "Error issuing book. Please check inputs.")
    else:
        # Pre-select book if passed via query param
        book_id = request.GET.get('book_id')
        initial_data = {}
        if book_id:
            try:
                book = Book.objects.get(pk=book_id)
                initial_data['book'] = book
            except Book.DoesNotExist:
                pass
        form = IssueBookForm(initial=initial_data)

    return render(request, 'library/issue_book.html', {'form': form})


@admin_required
def return_book(request, record_id):
    record = get_object_or_404(BorrowRecord, pk=record_id)

    if record.returned_date is not None:
        messages.warning(request, "This book has already been returned.")
        return redirect('borrowed_books')

    if request.method == 'POST':
        today = timezone.now().date()
        record.returned_date = today
        record.status = BorrowRecord.STATUS_RETURNED
        record.save()

        # Increase available copies
        book = record.book
        book.available_copies += 1
        book.save()

        messages.success(request, f"'{book.title}' returned by {record.user.username} successfully!")
        return redirect('borrowed_books')

    return render(request, 'library/return_book.html', {'record': record})


@admin_required
def borrowed_books(request):
    records = BorrowRecord.objects.filter(returned_date__isnull=True).order_by('due_date')
    
    paginator = Paginator(records, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'records': page_obj,
        'page_obj': page_obj,
    }
    return render(request, 'library/borrowed_books.html', context)


@admin_required
def returned_books(request):
    records = BorrowRecord.objects.filter(returned_date__isnull=False).order_by('-returned_date')
    
    paginator = Paginator(records, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'records': page_obj,
        'page_obj': page_obj,
    }
    return render(request, 'library/returned_books.html', context)


@admin_required
def overdue_books(request):
    today = timezone.now().date()
    records = BorrowRecord.objects.filter(
        returned_date__isnull=True,
        due_date__lt=today
    ).order_by('due_date')

    # Update overdue status
    records.update(status=BorrowRecord.STATUS_OVERDUE)

    context = {
        'records': records,
        'today': today
    }
    return render(request, 'library/overdue_books.html', context)


@admin_required
def history_view(request):
    records = BorrowRecord.objects.all().order_by('-issued_date')
    
    # Filters
    user_q = request.GET.get('user', '').strip()
    status_q = request.GET.get('status', '').strip()

    if user_q:
        records = records.filter(user__username__icontains=user_q)
    if status_q:
        records = records.filter(status=status_q)

    paginator = Paginator(records, 15)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'records': page_obj,
        'page_obj': page_obj,
        'user_q': user_q,
        'status_q': status_q,
    }
    return render(request, 'library/history.html', context)
