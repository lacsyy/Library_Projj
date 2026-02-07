from django.contrib import admin
from .models import Library, Author, Member, Book, Borrow


@admin.register(Library)
class LibraryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'location')
    search_fields = ('name', 'location')


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('id', 'author_name', 'contact_info')
    search_fields = ('author_name',)


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'contact_info')
    search_fields = ('name',)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'library')
    list_filter = ('library', 'author')
    search_fields = ('title',)


@admin.register(Borrow)
class BorrowAdmin(admin.ModelAdmin):
    list_display = ('id', 'book', 'member', 'borrow_date', 'return_date', 'is_returned')
    list_filter = ('borrow_date', 'return_date')
    search_fields = ('book__title', 'member__name')
    
    def is_returned(self, obj):
        return obj.return_date is not None
    is_returned.boolean = True
    is_returned.short_description = 'Returned'
