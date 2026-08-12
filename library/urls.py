from django.urls import path
from . import views

urlpatterns = [
    # Public & General
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    
    # Books
    path('books/', views.book_list, name='book_list'),
    path('books/<int:pk>/', views.book_detail, name='book_detail'),
    
    # User Profile & Loan Status
    path('profile/', views.profile_view, name='profile'),
    path('my-books/', views.my_books_view, name='my_books'),
    path('my-history/', views.my_history_view, name='my_history'),
    
    # Admin Management
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('books/add/', views.book_create, name='book_create'),
    path('books/<int:pk>/edit/', views.book_update, name='book_update'),
    path('books/<int:pk>/delete/', views.book_delete, name='book_delete'),
    
    path('users/', views.user_list, name='user_list'),
    path('users/<int:pk>/', views.user_detail, name='user_detail'),
    path('users/<int:pk>/toggle/', views.user_toggle_status, name='user_toggle_status'),
    
    path('issue/', views.issue_book, name='issue_book'),
    path('return/<int:record_id>/', views.return_book, name='return_book'),
    
    path('borrowed/', views.borrowed_books, name='borrowed_books'),
    path('returned/', views.returned_books, name='returned_books'),
    path('overdue/', views.overdue_books, name='overdue_books'),
    path('history/', views.history_view, name='history'),
]
