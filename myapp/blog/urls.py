from django.urls import path,include
from . import views
from .views import PostViewSet
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
router.register(r'posts',PostViewSet,basename='post')

urlpatterns = [

      path('',include(router.urls)),
#     path('create/',create_post,name="create_post"),
#     path('add_comment/<int:post_id>/',add_comment,name="add_comment"),
#     path('delete_comment/<int:comment_id>/',views.delete_comment,name="delete_comment"),
]