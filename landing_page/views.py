from django.shortcuts import render

# Create your views here.
def landing_page(request):
    return render(request, 'landing_page/landing_page.html')

def university_list(request):
    return render(request, 'landing_page/university_list.html')

def about_page(request):
    return render(request, 'landing_page/about_page.html')

def login_page(request):
    return render(request, 'landing_page/login.html')

def signup_page(request):
    return render(request, 'landing_page/signup.html')

def university_detail(request):
    return render(request, 'landing_page/university_detail.html')