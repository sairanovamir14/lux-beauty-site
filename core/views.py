from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def women(request):
    return render(request, 'women.html')

def men(request):
    return render(request, 'men.html')

def team(request):
    return render(request, 'team.html')

def contacts(request):
    return render(request, 'contacts.html')