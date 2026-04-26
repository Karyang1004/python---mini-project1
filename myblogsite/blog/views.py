from django.shortcuts import render, get_object_or_404
from .models import Post, Comment
from .forms import SignupForm, LoginForm

# Create your views here.
def post_list(request):
    posts = Post.objects.all()
    return render(request, 'post_list.html', {'posts' : posts})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = Comment.objects.filter(post=post)
    return render(request, 'post_detail.html', {'post' : post, 'comments' : comments})

def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            contact = form.cleaned_data['contact']
            password = form.cleaned_data['password']
            return render(request, 'success.html', {'name' : name})
    else:
        form = SignupForm()

    return render(request, 'signup.html',    {'form' : form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            return render(request, 'success.html', {'email' : email})
    else:
        form = LoginForm()

    return render(request, 'login.html',    {'form' : form})