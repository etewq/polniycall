from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('hello/', views.hello, name='hello'),
    path('people/add/', views.add_person, name='add_person'),
    path('people/<int:pk>/', views.person_detail, name='person_detail'),
    path('people/<int:pk>/edit/', views.edit_person, name='edit_person'),
    path('people/<int:pk>/delete/', views.delete_person, name='delete_person'),

    # 🔐 Authentication
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", views.user_logout, name="logout"),

]
