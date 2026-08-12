from django import forms
from django.contrib.auth.models import User
from .models import Book, MemberProfile, BorrowRecord
from django.utils import timezone
from datetime import timedelta

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = [
            'title', 'author', 'isbn', 'category', 'publisher', 
            'publication_year', 'description', 'total_copies', 
            'available_copies', 'shelf_location', 'cover_image_url'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter book title'}),
            'author': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter author name'}),
            'isbn': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. 978-0131103627'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'publisher': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Publisher name'}),
            'publication_year': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'e.g. 2023'}),
            'description': forms.Textarea(attrs={'class': 'form-textarea', 'rows': 4, 'placeholder': 'Book description...'}),
            'total_copies': forms.NumberInput(attrs={'class': 'form-input', 'min': 1}),
            'available_copies': forms.NumberInput(attrs={'class': 'form-input', 'min': 0}),
            'shelf_location': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Rack B, Shelf 4'}),
            'cover_image_url': forms.URLInput(attrs={'class': 'form-input', 'placeholder': 'https://example.com/cover.jpg'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        total = cleaned_data.get('total_copies')
        available = cleaned_data.get('available_copies')
        if total is not None and available is not None:
            if available > total:
                self.add_error('available_copies', 'Available copies cannot exceed total copies.')
        return cleaned_data


class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Password'}), label='Password')
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Confirm Password'}), label='Confirm Password')
    
    # Profile fields
    phone = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Phone Number'}))
    student_id = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Student ID / Member ID'}))
    department = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Department'}))
    address = forms.CharField(required=False, widget=forms.Textarea(attrs={'class': 'form-textarea', 'rows': 2, 'placeholder': 'Address'}))

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Username'}),
            'first_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Last Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Email Address'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password != confirm_password:
            self.add_error('confirm_password', "Passwords do not match.")
        return cleaned_data


class UserEditForm(forms.ModelForm):
    phone = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-input'}))
    student_id = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-input'}))
    department = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-input'}))
    address = forms.CharField(required=False, widget=forms.Textarea(attrs={'class': 'form-textarea', 'rows': 3}))
    is_active = forms.BooleanField(required=False, widget=forms.CheckboxInput(attrs={'class': 'form-checkbox'}))
    is_staff = forms.BooleanField(required=False, widget=forms.CheckboxInput(attrs={'class': 'form-checkbox'}), label="Admin Staff Access")

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'is_active', 'is_staff']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-input'}),
            'first_name': forms.TextInput(attrs={'class': 'form-input'}),
            'last_name': forms.TextInput(attrs={'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'class': 'form-input'}),
        }


class IssueBookForm(forms.Form):
    user = forms.ModelChoiceField(
        queryset=User.objects.filter(is_active=True),
        widget=forms.Select(attrs={'class': 'form-select'}),
        empty_label="-- Select Active Member --"
    )
    book = forms.ModelChoiceField(
        queryset=Book.objects.filter(available_copies__gt=0),
        widget=forms.Select(attrs={'class': 'form-select'}),
        empty_label="-- Select Available Book --"
    )
    issued_date = forms.DateField(
        initial=timezone.now().date,
        widget=forms.DateInput(attrs={'class': 'form-input', 'type': 'date'})
    )
    due_days = forms.IntegerField(
        initial=14,
        min_value=1,
        max_value=90,
        widget=forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Days allowed (default: 14)'}),
        label="Borrowing Duration (Days)"
    )

    def clean(self):
        cleaned_data = super().clean()
        book = cleaned_data.get('book')
        user = cleaned_data.get('user')

        if book and book.available_copies <= 0:
            self.add_error('book', f"'{book.title}' has no copies available right now.")
        
        if user and book:
            # Optional: check if user already has an active borrow of this exact book
            active_existing = BorrowRecord.objects.filter(
                user=user, 
                book=book, 
                returned_date__isnull=True
            ).exists()
            if active_existing:
                self.add_error('user', f"{user.username} already currently holds a copy of '{book.title}'.")

        return cleaned_data
