from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import SignupForm

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()  # Signals will auto-create the correct profile
            login(request, user)
            return redirect('dashboard')  # change to your landing page
    else:
        form = SignupForm()
    return render(request, 'accounts/signup.html', {'form': form})
