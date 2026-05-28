from django.db import models 


class Post(models.Model):
    """A single blog post"""
    title = models.CharField(max_length=200) 
    content = models.TextField()            
    created_at = models.DateTimeField(auto_now_add=True) 

    def __str__(self):
        return self.title 
    
   
class Comment(models.Model):
    """A comment attached to a blog post"""
    post = models.ForeignKey(Post, on_delete=models.CASCADE) 
    author = models.CharField(max_length=100)  
    text = models.TextField()  
    created_at = models.DateTimeField(auto_now_add=True)

    