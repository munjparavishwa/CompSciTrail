from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from common.auth import admin_required

@staff_member_required
@admin_required
def dashboard(request):
    context = {
        'headers': ['ID', 'Module', 'Status'],
        'rows': [
            [1, 'Public Website', 'Created'],
            [2, 'User Panel', 'Created'],
            [3, 'Web Admin', 'Created'],
        ]
    }
    return render(request, 'web_admin/dashboard.html', context)