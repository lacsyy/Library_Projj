from django.db import models


class Library(models.Model):
    """Library table"""
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=300)
    
    class Meta:
        db_table = 'library'
        verbose_name_plural = 'Libraries'
    
    def __str__(self):
        return self.name


class Author(models.Model):
    """Author table"""
    author_name = models.CharField(max_length=200)
    contact_info = models.TextField(blank=True, null=True)
    
    class Meta:
        db_table = 'author'
    
    def __str__(self):
        return self.author_name


class Member(models.Model):
    """Member table"""
    name = models.CharField(max_length=200)
    contact_info = models.TextField(blank=True, null=True)
    
    class Meta:
        db_table = 'member'
    
    def __str__(self):
        return self.name


class Book(models.Model):
    """Book table"""
    title = models.CharField(max_length=300)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    library = models.ForeignKey(Library, on_delete=models.CASCADE, related_name='books')
    
    class Meta:
        db_table = 'book'
    
    def __str__(self):
        return self.title


class Borrow(models.Model):
    """Borrow table - tracks book borrowing records"""
    borrow_date = models.DateField()
    return_date = models.DateField(blank=True, null=True)
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='borrows')
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name='borrows')
    
    class Meta:
        db_table = 'borrow'
    
    def __str__(self):
        return f"{self.member.name} borrowed {self.book.title} on {self.borrow_date}"
