from django.contrib import admin   #Import Django admin system 
from .models import Post, Comment  #Import our database models

# Let admin manage posts and comments 
admin.site.register(Post)      # Add/edit posts at /admin/
admin.site.register(Comment)   # Add/edit comments 