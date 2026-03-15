from django.shortcuts import render,redirect
from .models import Post
from .forms import PostForm

def home(request):
    posts = Post.objects.filter(is_active=True)
    return render(request,'home.html',{'posts':posts})


def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('thanks')
    else:
        form = PostForm()
    return render(request, 'post_create.html', {'form': form})


def thanks(request):
    return render(request,'thanks.html')
