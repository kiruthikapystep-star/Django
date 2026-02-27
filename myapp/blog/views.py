from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import Post,Comment
from .forms import PostForm,CommentForm
from rest_framework import viewsets
from .serializers import PostSerializer,AuthorSerializer

# Create your views here.

# def index(requests):
#     return HttpResponse("welcome to blog home page")
class PostViewSet(viewsets.ModelViewSet):
    queryset=Post.objects.select_related('author').prefetch_related('comments')
    serializer_class=PostSerializer

# def post_list(request):
#     posts=Post.objects.select_related('author').prefetch_related('comments')
#     return render(request,'post_list.html',{'posts':posts})

# def create_post(request):
#     if request.method=='POST':
#         form=PostForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('post_list')
#     else:
#         form=PostForm()
#         return render(request,'create_post.html',{'form':form})
# def add_comment(request,post_id):

#     post=get_object_or_404(Post,id=post_id)
#     if request.method=='POST':
#         form=CommentForm(request.POST)
#         if form.is_valid():
#             comment=form.save(commit=False)
#             comment.post=post
#             comment.save()
#             return redirect('post_list')
#     else:
#         form=CommentForm()
#         return render(request,'add_comment.html',{'form':form})


# def delete_comment(request, comment_id):
#     comment=get_object_or_404(Comment, id=comment_id)
#     if request.method == 'POST':
#         comment.delete()
#     return redirect('post_list')

