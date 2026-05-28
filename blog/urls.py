# blog/urls.py
"""URL configuration for the blog app.

Maps URL paths to view functions.
"""

from django.urls import path
from . import views   

urlpatterns = [
    path('', views.home, name='home'),                    # Home page → http://127.0.0.1:8000/
    path('post/<int:id>/', views.post_detail, name='post_detail'),  # Single post
    path('new/', views.new_post, name='new_post'),        # NCreate new post form
]