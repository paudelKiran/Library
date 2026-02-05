from django.urls import path 
from . import views 

urlpatterns=[
    path('', views.index, name='index'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('books/', views.books_view, name='books'),
    path('books/borrow/<int:book_id>/', views.borrow_book, name='borrow_book'),
    path('books/return/<int:book_id>/', views.return_book, name='return_book'),
    path('my-books/', views.my_books, name='my_books'),
]