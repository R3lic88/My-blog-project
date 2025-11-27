from django.shortcuts import render, get_object_or_404, redirect 
from .models import Post, Comment  # Import our database models


def home(request):
    """
    Display the home page showing all blog posts.

    Orders posts by creation date (newest first) and passes them to the template.
    """
    posts = Post.objects.all().order_by('-created_at')  
    return render(request, 'blog/home.html', {'posts': posts})
    

def post_detail(request, id):
    """
    Show a single post with its comments.

    Also handles adding a new comment via post
    """
    
    post = get_object_or_404(Post, id=id)  
    comments = post.comment_set.all().order_by('-created_at')  

    if request.method == 'POST':
        author = request.POST['author']   
        text = request.POST['text']       
        Comment.objects.create(post=post, author=author, text=text)  
        return redirect('post_detail', id=id)  

    
    return render(request, 'blog/detail.html', {
        'post': post,
        'comments': comments
    })

def new_post(request):
    """
    Create a new blog post.
    
    - GET: Display empty form.
    - POST: Save post and redirect to its detail page.
    """

    if request.method == 'POST':  
        title = request.POST['title']  
        content = request.POST['content']  
        Post.objects.create(title=title, content=content)  
        return redirect('home')  


    return render(request, 'blog/new.html')