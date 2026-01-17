from pages.forms import PostForm, CommentForm
from django.shortcuts import get_object_or_404, redirect, render
from pages.models import Post

def post_view(request, pk):
    post = get_object_or_404(Post, pk=pk)         
    comments = post.comments.all()                 
    form = CommentForm()                           

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post                   
            comment.save()
            return redirect('post_view', pk=post.pk)

    context = {
        'post': post,
        'comments': comments,
        'form': form,
    }
    return render(request, 'post_view.html', context)
