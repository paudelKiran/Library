from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Book, BorrowRecord

# Create your views here.

def index(request):
    return render(request, 'index.html')

def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        full_name = request.POST.get('full_name')
        password = request.POST.get('password')
        
        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html')
        
        if User.objects.filter(email=email).exists():
            return render(request, 'signup.html')
        
        user = User.objects.create_user(username=username, email=email, password=password)
        if full_name:
            first_name, *last_name = full_name.split()
            user.first_name = first_name
            user.last_name = ' '.join(last_name) if last_name else ''
            user.save()
        
        return redirect('login')
    
    return render(request, 'signup.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('books')
    
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('index')



def books_view(request):
    books = Book.objects.all()
    return render(request, 'books.html', {'books': books})

@login_required(login_url='login')
def borrow_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    
    if book.is_available:
        BorrowRecord.objects.create(user=request.user, book=book)
        book.is_available = False
        book.save()
    
    return redirect('books')

@login_required(login_url='login')
def return_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    
    # Find the active borrow record
    borrow_record = BorrowRecord.objects.filter(
        user=request.user,
        book=book,
        is_returned=False
    ).first()
    
    if borrow_record:
        borrow_record.is_returned = True
        borrow_record.return_date = timezone.now()
        borrow_record.save()
        
        # Mark book as available
        book.is_available = True
        book.save()
    
    return redirect('my_books')

@login_required(login_url='login')
def my_books(request):
    borrowed_books = BorrowRecord.objects.filter(
        user=request.user,
        is_returned=False
    )
    return render(request, 'my_books.html', {'borrowed_books': borrowed_books})
