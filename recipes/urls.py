from django.urls import path
from recipes import admin
from recipes.views import home
# dominio/recipes/home
urlpatterns = [
    path('home/', home), # Home
   
]
