from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout



# --------------------------------------------------------------
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')

        error = None
        if not username or not password:
            error = 'do not be emptu'
        elif password != password2:
            error = 'Passwords ne sovpadayet'
        elif User.objects.filter(username=username).exists():
            error = 'Username was taken '

        if error:
            return render(request, 'accounts/register.html', {'error': error, 'username': username})

        User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'accounts/register.html')

# ---------------------------------------------------------------------
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is None:
            return render(request, 'accounts/login.html', {'error': 'wrong name or password', 'username': username})
        login(request, user)
        return redirect('post_list')
    return render(request, 'accounts/login.html')
# ---------------------------------------------------------------


def logout_view(request):
    if request.method == 'POST':
        logout(request)
    return redirect('login')
