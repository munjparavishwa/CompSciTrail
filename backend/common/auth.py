from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required


def user_required(view):
    return login_required(view)


def admin_required(view):
    return staff_member_required(view)