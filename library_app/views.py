from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Library, Author, Member, Book, Borrow
from datetime import datetime


# ========== HOME ==========
def home(request):
    """Home page with dashboard"""
    context = {
        'total_libraries': Library.objects.count(),
        'total_books': Book.objects.count(),
        'total_members': Member.objects.count(),
        'total_authors': Author.objects.count(),
        'active_borrows': Borrow.objects.filter(return_date__isnull=True).count(),
    }
    return render(request, 'home.html', context)


# ========== LIBRARY CRUD ==========
def library_list(request):
    """READ: Display all libraries"""
    libraries = Library.objects.all()
    return render(request, 'library/library_list.html', {'libraries': libraries})


def library_create(request):
    """CREATE: Add a new library"""
    if request.method == 'POST':
        name = request.POST.get('name')
        location = request.POST.get('location')
        
        Library.objects.create(name=name, location=location)
        messages.success(request, 'Library created successfully!')
        return redirect('library_list')
    
    return render(request, 'library/library_form.html')


def library_update(request, pk):
    """UPDATE: Edit an existing library (BONUS)"""
    library = get_object_or_404(Library, pk=pk)
    
    if request.method == 'POST':
        library.name = request.POST.get('name')
        library.location = request.POST.get('location')
        library.save()
        messages.success(request, 'Library updated successfully!')
        return redirect('library_list')
    
    return render(request, 'library/library_form.html', {'library': library})


def library_delete(request, pk):
    """DELETE: Remove a library"""
    library = get_object_or_404(Library, pk=pk)
    
    if request.method == 'POST':
        library.delete()
        messages.success(request, 'Library deleted successfully!')
        return redirect('library_list')
    
    return render(request, 'library/library_confirm_delete.html', {'library': library})


# ========== AUTHOR CRUD ==========
def author_list(request):
    """READ: Display all authors"""
    authors = Author.objects.all()
    return render(request, 'author/author_list.html', {'authors': authors})


def author_create(request):
    """CREATE: Add a new author"""
    if request.method == 'POST':
        author_name = request.POST.get('author_name')
        contact_info = request.POST.get('contact_info')
        
        Author.objects.create(author_name=author_name, contact_info=contact_info)
        messages.success(request, 'Author created successfully!')
        return redirect('author_list')
    
    return render(request, 'author/author_form.html')


def author_update(request, pk):
    """UPDATE: Edit an existing author (BONUS)"""
    author = get_object_or_404(Author, pk=pk)
    
    if request.method == 'POST':
        author.author_name = request.POST.get('author_name')
        author.contact_info = request.POST.get('contact_info')
        author.save()
        messages.success(request, 'Author updated successfully!')
        return redirect('author_list')
    
    return render(request, 'author/author_form.html', {'author': author})


def author_delete(request, pk):
    """DELETE: Remove an author"""
    author = get_object_or_404(Author, pk=pk)
    
    if request.method == 'POST':
        author.delete()
        messages.success(request, 'Author deleted successfully!')
        return redirect('author_list')
    
    return render(request, 'author/author_confirm_delete.html', {'author': author})


# ========== MEMBER CRUD ==========
def member_list(request):
    """READ: Display all members"""
    members = Member.objects.all()
    return render(request, 'member/member_list.html', {'members': members})


def member_create(request):
    """CREATE: Add a new member"""
    if request.method == 'POST':
        name = request.POST.get('name')
        contact_info = request.POST.get('contact_info')
        
        Member.objects.create(name=name, contact_info=contact_info)
        messages.success(request, 'Member created successfully!')
        return redirect('member_list')
    
    return render(request, 'member/member_form.html')


def member_update(request, pk):
    """UPDATE: Edit an existing member (BONUS)"""
    member = get_object_or_404(Member, pk=pk)
    
    if request.method == 'POST':
        member.name = request.POST.get('name')
        member.contact_info = request.POST.get('contact_info')
        member.save()
        messages.success(request, 'Member updated successfully!')
        return redirect('member_list')
    
    return render(request, 'member/member_form.html', {'member': member})


def member_delete(request, pk):
    """DELETE: Remove a member"""
    member = get_object_or_404(Member, pk=pk)
    
    if request.method == 'POST':
        member.delete()
        messages.success(request, 'Member deleted successfully!')
        return redirect('member_list')
    
    return render(request, 'member/member_confirm_delete.html', {'member': member})


# ========== BOOK CRUD ==========
def book_list(request):
    """READ: Display all books"""
    books = Book.objects.select_related('author', 'library').all()
    return render(request, 'book/book_list.html', {'books': books})


def book_create(request):
    """CREATE: Add a new book"""
    if request.method == 'POST':
        title = request.POST.get('title')
        author_id = request.POST.get('author_id')
        library_id = request.POST.get('library_id')
        
        Book.objects.create(
            title=title,
            author_id=author_id,
            library_id=library_id
        )
        messages.success(request, 'Book created successfully!')
        return redirect('book_list')
    
    authors = Author.objects.all()
    libraries = Library.objects.all()
    return render(request, 'book/book_form.html', {
        'authors': authors,
        'libraries': libraries
    })


def book_update(request, pk):
    """UPDATE: Edit an existing book (BONUS)"""
    book = get_object_or_404(Book, pk=pk)
    
    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author_id = request.POST.get('author_id')
        book.library_id = request.POST.get('library_id')
        book.save()
        messages.success(request, 'Book updated successfully!')
        return redirect('book_list')
    
    authors = Author.objects.all()
    libraries = Library.objects.all()
    return render(request, 'book/book_form.html', {
        'book': book,
        'authors': authors,
        'libraries': libraries
    })


def book_delete(request, pk):
    """DELETE: Remove a book"""
    book = get_object_or_404(Book, pk=pk)
    
    if request.method == 'POST':
        book.delete()
        messages.success(request, 'Book deleted successfully!')
        return redirect('book_list')
    
    return render(request, 'book/book_confirm_delete.html', {'book': book})


# ========== BORROW CRUD ==========
def borrow_list(request):
    """READ: Display all borrow records"""
    borrows = Borrow.objects.select_related('book', 'member', 'book__author').all()
    return render(request, 'borrow/borrow_list.html', {'borrows': borrows})


def borrow_create(request):
    """CREATE: Add a new borrow record"""
    if request.method == 'POST':
        borrow_date = request.POST.get('borrow_date')
        return_date = request.POST.get('return_date')
        book_id = request.POST.get('book_id')
        member_id = request.POST.get('member_id')
        
        Borrow.objects.create(
            borrow_date=borrow_date,
            return_date=return_date if return_date else None,
            book_id=book_id,
            member_id=member_id
        )
        messages.success(request, 'Borrow record created successfully!')
        return redirect('borrow_list')
    
    books = Book.objects.select_related('author').all()
    members = Member.objects.all()
    return render(request, 'borrow/borrow_form.html', {
        'books': books,
        'members': members
    })


def borrow_update(request, pk):
    """UPDATE: Edit an existing borrow record (BONUS)"""
    borrow = get_object_or_404(Borrow, pk=pk)
    
    if request.method == 'POST':
        borrow.borrow_date = request.POST.get('borrow_date')
        return_date = request.POST.get('return_date')
        borrow.return_date = return_date if return_date else None
        borrow.book_id = request.POST.get('book_id')
        borrow.member_id = request.POST.get('member_id')
        borrow.save()
        messages.success(request, 'Borrow record updated successfully!')
        return redirect('borrow_list')
    
    books = Book.objects.select_related('author').all()
    members = Member.objects.all()
    return render(request, 'borrow/borrow_form.html', {
        'borrow': borrow,
        'books': books,
        'members': members
    })


def borrow_delete(request, pk):
    """DELETE: Remove a borrow record"""
    borrow = get_object_or_404(Borrow, pk=pk)
    
    if request.method == 'POST':
        borrow.delete()
        messages.success(request, 'Borrow record deleted successfully!')
        return redirect('borrow_list')
    
    return render(request, 'borrow/borrow_confirm_delete.html', {'borrow': borrow})
