
from django.contrib import admin
from django.urls import path
from pril import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name="home"),
    path('login/', views.login_view, name="login"),
    path('logout/', views.logout_view, name="logout"),
    path('register/', views.register_view, name='register'),
    path('add/', views.book_add, name="add"),
    path('edit/<int:pk>', views.book_edit, name="edit"),
    path('delete/<int:pk>', views.book_delete, name="edit"),
]
