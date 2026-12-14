from django.shortcuts import render
from common.auth import user_required

@user_required
def dashboard(request):

    context = {
        'headers': ['ID', 'Course', 'Progress'],
        'rows': [
            [1, 'Python', '60%'],
            [2, 'Java', '30%'],
            [3, 'SQL', '80%'],
        ]
    }

    return render(
        request,
        'accounts/dashboard.html',
        context
    )