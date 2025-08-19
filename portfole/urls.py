from django.urls import path
from .views import *

urlpatterns = [
    path('', hello, name='hello'),
    path('home/', home_view, name='home'),
    path('about/', about_view, name='about'),
    path('skills/', skills_view, name='skills'),
    path('projects/', projects_view, name='projects'),
    path('contact/', contact_view, name='contact'),
]
