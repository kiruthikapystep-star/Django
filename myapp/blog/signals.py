from django.db.models.signals import post_delete
from django.dispatch import receiver
from .models import Comment

@receiver(post_delete,sender=Comment)
def comment_deleted_signal(sender,instance,**kwargs):
    print(f"comment with id{instance.post.title} has been deleted.")