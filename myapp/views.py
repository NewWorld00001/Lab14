from django.shortcuts import render, redirect
from .models import Comment
from .forms import CommentForm


def index(request):
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = CommentForm()

    comments = Comment.objects.all()
    return render(request, 'myapp/index.html', {'form': form, 'comments': comments})


def xss_demo(request):
    if request.method == 'POST':
        author = request.POST.get('author', '')
        text = request.POST.get('text', '')
        Comment.objects.create(author=author, text=text)
        return redirect('xss_demo')

    comments = Comment.objects.all()
    return render(request, 'myapp/xss_demo.html', {'comments': comments})


def no_csrf(request):
    return render(request, 'myapp/no_csrf.html')


def sql_demo(request):
    search = request.GET.get('search', '')
    results = []
    if search:
        results = Comment.objects.filter(author__icontains=search)
    return render(request, 'myapp/sql_demo.html', {'search': search, 'results': results})
