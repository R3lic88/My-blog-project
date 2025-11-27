"""
Admin configuration for the blog app.

Registers the post and comment models so they appear in Django admin.
"""

from django.contrib import admin   
from .models import Post, Comment  

# These two lines make Post and Comment editable at /admin/ 
admin.site.register(Post)      
admin.site.register(Comment)   