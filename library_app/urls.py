from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # Library URLs
    path('libraries/', views.library_list, name='library_list'),
    path('libraries/create/', views.library_create, name='library_create'),
    path('libraries/<int:pk>/update/', views.library_update, name='library_update'),
    path('libraries/<int:pk>/delete/', views.library_delete, name='library_delete'),
    
    # Author URLs
    path('authors/', views.author_list, name='author_list'),
    path('authors/create/', views.author_create, name='author_create'),
    path('authors/<int:pk>/update/', views.author_update, name='author_update'),
    path('authors/<int:pk>/delete/', views.author_delete, name='author_delete'),
    
    # Member URLs
    path('members/', views.member_list, name='member_list'),
    path('members/create/', views.member_create, name='member_create'),
    path('members/<int:pk>/update/', views.member_update, name='member_update'),
    path('members/<int:pk>/delete/', views.member_delete, name='member_delete'),
    
    # Book URLs
    path('books/', views.book_list, name='book_list'),
    path('books/create/', views.book_create, name='book_create'),
    path('books/<int:pk>/update/', views.book_update, name='book_update'),
    path('books/<int:pk>/delete/', views.book_delete, name='book_delete'),
    
    # Borrow URLs
    path('borrows/', views.borrow_list, name='borrow_list'),
    path('borrows/create/', views.borrow_create, name='borrow_create'),
    path('borrows/<int:pk>/update/', views.borrow_update, name='borrow_update'),
    path('borrows/<int:pk>/delete/', views.borrow_delete, name='borrow_delete'),
]
