from django.urls import path
from app1.views import index,home,about,courses,contact

urlpatterns = [
    path('',index),
    path('home/',home),
    path('about/',about),
    path('contact/',contact ,name='contacts'),
    path('courses/',courses),
]