from django.test import TestCase
from django.urls import reverse
from .models import Post 

# Create your tests here.
def setUp(self):

    """Runs before every test - creates a test post"""
    
    Post.objects.create(title="Test Post", content="This is a test post")

def test_home_page_status_code(self):

    """Test that home page loads successfully"""

    response = self.client.get('/')
    self.assertEqual(response.status_code, 200)

def test_home_page_uses_correct_template(self):

    """Test that home page uses the right HTML file"""

    response = self,client.get(reverse('home'))
    self.assertTemplateUsed(response, 'blog/home.html')

def test_home_page_shows_posts(self):

    """Test that our test post appears on the home page"""

    response = self.client.get('/')
    self.assertContains(response, "Test Post")

def test_post_detail_page(self):

    """Test that we can view a single post"""

    post = Post.object.first()
    response = self.client.get(reverse('post_detail', args=[post.id]))
    self.assertEqual(response.status_code, 200)
    self.assertContains(response, "Test Post")