from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('artist/<int:artist_id>/', views.artist_detail, name='artist_detail'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Пути для новых интерактивных функций
    path('delete-product/<int:product_id>/', views.delete_product, name='delete_product'),
    path('delete-post/<int:post_id>/', views.delete_post, name='delete_post'),
    path('update-order-status/<int:order_id>/', views.update_order_status, name='update_order_status'),
]