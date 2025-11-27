from django.urls import path
from Auth.apis import signup , login , check_user , logout_user
from Auth.views import SignupView , LoginView , dashboardView
urlpatterns = [
    path("signup",signup,name="signup"),
    path("login",login,name="login"),
    path("check_user",check_user,name="check_user"),
    path("logout_user",logout_user,name="logout_user"),
    path("signup_view",SignupView,name="signup_view"),
    path("login_view",LoginView,name="login_view"),
    path("dashboard_view",dashboardView,name="dashboard_view"),
]