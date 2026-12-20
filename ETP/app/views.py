from django.shortcuts import render
from django.http import HttpResponseForbidden

books = [
    {
        'id': 1, 
        'title': 'Python Basics', 
        'genre': 'fiction', 
        'is_published': True
    },
    {
        'id': 2, 
        'title': 'Django Guide', 
        'genre': 'technology', 
        'is_published': True
    },
    {
        'id': 3, 
        'title': 'Web Development', 
        'genre': 'fiction', 
        'is_published': False
    },
    {
        'id': 4, 
        'title': 'Java Programming', 
        'genre': 'technology', 
        'is_published': True
    },
    {
        'id': 5, 
        'title': 'Database Systems', 
        'genre': 'education', 
        'is_published': True
    },
    {
        'id': 6, 
        'title': 'C Programming', 
        'genre': 'technology', 
        'is_published': True
    },
    {
        'id': 7, 
        'title': 'English Stories', 
        'genre': 'fiction', 
        'is_published': True
    },
    {
        'id': 8, 
        'title': 'Data Science', 
        'genre': 'education', 
        'is_published': True
    },
    {
        'id': 9, 
        'title': 'Machine Learning', 
        'genre': 'technology', 
        'is_published': True
    },
    {
        'id': 10, 
        'title': 'Computer Networks', 
        'genre': 'education', 
        'is_published': True
    },
    {
        'id': 11, 
        'title': 'Artificial Intelligence', 
        'genre': 'technology', 
        'is_published': True
    }
]

def book_list(request):

    genre = request.GET.get('genre')

    if genre:
        book_list = [b for b in books if b['genre'] == genre]
    else:
        book_list = books

    return render(request, 'book_list.html', {'books': book_list})


def book_detail(request, id):

    book = next((b for b in books if b['id'] == id), None)

    if book is None or not book['is_published']:
        return HttpResponseForbidden("403 Forbidden: Book not available.")

    return render(request, 'book_detail.html', {'book': book})