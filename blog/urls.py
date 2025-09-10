from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('home/',views.home, name='home'),
    path('login/', views.login),
    path('signup/',views.signup),
    path('mypost/',views.mypost),
    path('newpost/',views.newpost),
    path('signout/',views.signout),
    path('delete_post/<int:post_id>/',views.delete_post,name='delete_post')
]
