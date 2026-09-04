from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.index, name='index'), #route for index page
    path('home1/', views.home1, name='home1'), #route for home page with context
    path('filter/', views.filter,name='filter'),
    path('hello/', views.hello), #route for hello page
    path('about/', views.about), #route for about page
    path('home/', views.home, name='home'), #route for home page with name
    path('task/', views.task),
    path('task2/', views.task2),
    path('greet/<str:name>/', views.greet),
    path('menu/<str:item>/', views.menu),
    path('recipe/', views.recipe), #route for recipe with query parameter
    path('recipe1/', views.recipe1, name='recipe'), #route for recipe with query parameter and name
    path('calculator/', views.calculator, name='calculator'), #route for calculator with query parameter and name
    re_path(r'^user/(?P<username>[a-zA-Z]*)>/$',
            views.user_profile)
]
