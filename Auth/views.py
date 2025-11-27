from django.shortcuts import render

# Create your views here.
def SignupView(request):
    return render(request , "Dashboard/signup.html")

def LoginView(request):
    return render(request , "Dashboard/login.html")


def dashboardView(request):
    return render(request , "Dashboard/dashboard.html")