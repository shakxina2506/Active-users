from django.urls import path
from .views import home,post_create,thanks
urlpatterns = [
    path('',home,name='home'),
    path('post/create/',post_create,name='post_create'),
    path('thanks/',thanks,name='thanks'),
]
