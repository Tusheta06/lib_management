from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
from django.core.exceptions import ValidationError

class Book(models.Model):
    CATEGORY_CHOICES = [
        ('Programming', 'Programming & Tech'),
        ('Fiction', 'Fiction & Literature'),
        ('Science', 'Science & Technology'),
        ('History', 'History & Biography'),
        ('Business', 'Business & Economics'),
        ('Mathematics', 'Mathematics'),
        ('Arts', 'Arts & Design'),
        ('Other', 'Other General'),
    ]

    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    isbn = models.CharField(max_length=20, unique=True, blank=True, null=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Other')
    publisher = models.CharField(max_length=150, blank=True)
    publication_year = models.IntegerField(null=True, blank=True)
    description = models.TextField(blank=True)
    total_copies = models.PositiveIntegerField(default=1)
    available_copies = models.PositiveIntegerField(default=1)
    shelf_location = models.CharField(max_length=50, blank=True, help_text="e.g. A-12, Shelf 3")
    cover_image_url = models.CharField(max_length=500, blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['title']

    def __str__(self):
        return f"{self.title} by {self.author}"

    @property
    def is_available(self):
        return self.available_copies > 0

    def clean(self):
        if self.available_copies > self.total_copies:
            raise ValidationError({'available_copies': 'Available copies cannot exceed total copies.'})


class MemberProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    student_id = models.CharField(max_length=50, unique=True, blank=True, null=True)
    department = models.CharField(max_length=100, blank=True)
    joined_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} ({self.student_id or 'Member'})"


class BorrowRecord(models.Model):
    STATUS_BORROWED = 'BORROWED'
    STATUS_RETURNED = 'RETURNED'
    STATUS_OVERDUE = 'OVERDUE'

    STATUS_CHOICES = [
        (STATUS_BORROWED, 'Borrowed'),
        (STATUS_RETURNED, 'Returned'),
        (STATUS_OVERDUE, 'Overdue'),
    ]

    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='borrow_records')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='borrow_records')
    issued_date = models.DateField(default=timezone.now)
    due_date = models.DateField()
    returned_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_BORROWED)

    class Meta:
        ordering = ['-issued_date']

    def save(self, *args, **kwargs):
        if not self.due_date:
            self.due_date = self.issued_date + timedelta(days=14)
        # Update dynamic overdue status if not returned
        if self.returned_date is None and timezone.now().date() > self.due_date:
            self.status = self.STATUS_OVERDUE
        elif self.returned_date is not None:
            self.status = self.STATUS_RETURNED
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.book.title} issued to {self.user.username} (Due: {self.due_date})"

    @property
    def is_overdue(self):
        if self.status == self.STATUS_RETURNED or self.returned_date is not None:
            return False
        return timezone.now().date() > self.due_date

    @property
    def days_overdue(self):
        if self.is_overdue:
            return (timezone.now().date() - self.due_date).days
        return 0

    @property
    def days_remaining(self):
        if self.returned_date or self.is_overdue:
            return 0
        diff = (self.due_date - timezone.now().date()).days
        return max(0, diff)
