from django.urls import path
from . import views

urlpatterns = [
    path('', views.signup, name='signup'),       # root shows Sign Up page
    path('login/', views.user_login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add-vehicle/', views.add_vehicle, name='add_vehicle'),
    path('book-service/', views.book_service, name='book_service'),
    path('logout/', views.custom_logout, name='custom_logout'),
   path('booking/<int:id>/', views.booking_detail, name='booking_detail'),  


]
