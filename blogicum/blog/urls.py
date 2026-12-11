from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.index, name='index'),
    path('category/<slug:slug>/', views.category_posts, name='category_posts'),
    path('posts/<int:pk>/', views.post_detail, name='post_detail'),
    path('posts/create/', views.PostCreateView.as_view(), name='post_create'),
    path('auth/registration/', views.RegisterView.as_view(), name='registration'),
    path('profile/<str:username>/', views.profile, name='profile'),
    path('auth/edit_profile/', views.edit_profile, name='edit_profile'),
]
