from django.urls import path
from .views import home, detail, create_post, edit_post, delete_post

urlpatterns = [
    path('', home, name='home'),
    path('post/new/', create_post, name='create_post'),
    path('post/<int:post_id>/', detail, name='detail'),
    path('post/<int:post_id>/edit/', edit_post, name='edit_post'),
    path('post/<int:post_id>/delete/', delete_post, name='delete_post'),
]