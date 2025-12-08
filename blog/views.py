from django.shortcuts import render, get_object_or_404, redirect 
# render → combine data + HTML
# get_object_or_404 → find post or show 404
# redirect → go to another page
from .models import Post, Comment  # Import our database models
"""
Blog views - improved post display.

Features added:
- Show full date + time on posts
- Longer preview (50 words) on home page
- Condensed message (short preview) for better readability
"""
# HOME PAGE: Show all posts
def home(request):
    """
    Display all blog posts (newest first)
    
    Shows title, condensed 50-word preview, and full date + time.
    """
    posts = Post.objects.all().order_by('-created_at')  # Get all posts, newest first
    return render(request, 'blog/home.html', {'posts': posts})
    # render = combine template + data and return HTML

# POST DETAIL PAGE: Show one post + comments + form
def post_detail(request, id):
    """
    Show a single post with full content and comments.
    
    Also display full date + time (e.g., 28 nov 2025 14:30).
    """
    post = get_object_or_404(Post, id=id)  # Get post or show 404 if not found
    comments = post.comment_set.all().order_by('-created_at')  # All comments for this post

    # If user submitted a comment
    if request.method == 'POST':
        author = request.POST['author']   # Get name from form
        text = request.POST['text']       # Get comment from form
        Comment.objects.create(post=post, author=author, text=text)  # Save to DB
        return redirect('post_detail', id=id)  # Go back to same page

    # Show the detail page (GET request)
    return render(request, 'blog/detail.html', {
        'post': post,
        'comments': comments
    })

# NEW POST PAGE: Form to create a post
def new_post(request):
    if request.method == 'POST':  # User clicked "Save"
        title = request.POST['title']   #Get title from form
        content = request.POST['content']  # Get content from form
        Post.objects.create(title=title, content=content)  # Save new post
        return redirect('home')  # Go back to home page

    # Just show the empty form (GET request)
    return render(request, 'blog/new.html')