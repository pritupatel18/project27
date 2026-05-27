from django.urls import path
from app1.views import home,contact,about,courses,java,python

urlpatterns = [
    path('home/', home),
    path('contact/',contact),
    path('about/',about),
    path('courses/',courses),
    path('courses/java/',java),
    path('courses/python/',python),

]
