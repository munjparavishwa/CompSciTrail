from django.shortcuts import render


def home(request):
    context = {
        'headers': ['ID', 'Course', 'Status'],
        'rows': [
            [1, 'Python', 'Active'],
            [2, 'Java', 'Active'],
            [3, 'SQL', 'Active'],
        ]
    }

    return render(request, 'public_site/home.html', context)