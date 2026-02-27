from django.db import models
# Create your models here.
# class Post(models.Model):
#     title = models.CharField(max_length=200)
#     content = models.TextField()
#     created_at= models.DateTimeField(auto_now_add=True)
#     def __str__(self):
#         return self.title


# class category(models.Model):
#     name=models.CharField(max_length=100)

#     def __str__(self):
#         return self.name

class Author(models.Model):
    name=models.CharField(max_length=100)
    def __str__(self):
        return self.name
class Post(models.Model):
    title=models.CharField(max_length=100)
    author=models.ForeignKey(Author,related_name="posts",on_delete=models.CASCADE)
    def __str__(self):
        return self.title
class Comment(models.Model):
    text=models.TextField(default="null")
    post=models.ForeignKey(Post,related_name="comments",on_delete=models.CASCADE)
    def __str__(self):
        return self.text[:20]
