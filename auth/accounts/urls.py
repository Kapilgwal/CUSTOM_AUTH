from . import views
from django.urls import path,include

urlpatterns = [
    path('register/',views.registerView.as_view()),
    path('login/',views.LoginView.as_view()),
    path('logout/',views.LogoutView.as_view()),
    path('me/',views.MeView.as_view()),
]
