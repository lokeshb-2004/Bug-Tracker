from django.urls import path
from account import views

urlpatterns=[
    path('',views.register,name="register"),
    path('login',views.user_login,name="login"),
    path('home', views.home,name="home"),
    path('logout',views.user_logout,name="logout"),
    path('user',views.user,name="user"),
    path('update', views.update, name="update"),
    path('forget',views.forget,name="forget"),
    path('password',views.password,name='password')
    ]