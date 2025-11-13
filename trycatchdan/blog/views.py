from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from blog.models import Post, Comment, Category
from blog.forms import CommentForm

def blog_index(request):
    # ordena por created_at (ou use a ordenação padrão do modelo)
    posts = Post.objects.all().order_by("-created_at")
    context = {
        "posts": posts,
    }
    return render(request, "blog/index.html", context)

def blog_category(request, category):
    # match by name (case-insensitive); if you later add a slug field, switch to that
    cat = get_object_or_404(Category, name__iexact=category)
    posts = Post.objects.filter(categories=cat).order_by("-created_at")
    context = {
        "category": cat.name,
        "posts": posts,
    }
    return render(request, "blog/category.html", context)

def blog_detail(request, pk):
    post = Post.objects.get(pk=pk)
    form = CommentForm()
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = Comment(
                author=form.cleaned_data["author"],
                body=form.cleaned_data["body"],
                post=post,
            )
            comment.save()
            return HttpResponseRedirect(request.path_info)

    comments = Comment.objects.filter(post=post)
    context = {
        "post": post,
        "comments": comments,
        "form": CommentForm(),
    }
    return render(request, "blog/detail.html", context)