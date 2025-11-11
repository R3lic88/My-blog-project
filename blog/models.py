from django.db import models # Import Django database tools

# Create your models here.
# This is a blog post
class Post(models.Model):
    title = models.CharField(max_length=200) # Title of the post
    content = models.TextField()             # Full blog content
    created_at = models.DateTimeField(auto_now_add=True) # Auto-set when created

    def __str__(self):
        return self.title # Show title in admin instead of 'post object'
    
 # This is a comment on a post   
class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE) # links to one post
    author = models.CharField(max_length=100)  # Name of person commenting
    text = models.TextField()  # Comment text
    created_at = models.DateTimeField(auto_now_add=True)

    # on_delete=models.CASCADE means: if post is deleted, delete its comments too