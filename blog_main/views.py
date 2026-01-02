
from django.shortcuts import render
from blogs.models import Category, Blog

def Home (request):
    categories = Category.objects.all()
    featured_post = Blog.objects.filter(is_featured =True, status='Published').order_by('updated_at')
    post = Blog.objects.filter(is_featured = False, status='Published')
    context = {
        'categories' : categories,
        'featured_post' : featured_post,
        'posts' : post,
    }
    print(categories, featured_post)
    return render(request, 'index.html', context)

