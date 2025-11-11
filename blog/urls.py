# blog/urls.py
# This file tells Django which pages belong to the blog app

from django.urls import path
from . import views   # "." means "import from the same folder"

urlpatterns = [
    path('', views.home, name='home'),                    # Home page → http://127.0.0.1:8000/
    path('post/<int:id>/', views.post_detail, name='post_detail'),  # Detail page → /post/1/
    path('new/', views.new_post, name='new_post'),        # New post form → /new/
]