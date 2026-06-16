from django.shortcuts import render
from datetime import datetime

def home(request):
    context = {
        'page_title': 'Welcome to Todo List',
        'current_date': datetime.now(),
        'tasks': [
            'complete assignment',
            'study django',
            'practice templates',
            'submit project'
        ]
    }

    return render(request, 'home.html', context)


def about(request):
    context = {
        'description':
        'This project demonstrates Django template inheritance, filters and tags.',

        'features': [
            'Template Inheritance',
            'Filters',
            'Tags',
            'Dynamic Data'
        ]
    }

    return render(request, 'about.html', context)