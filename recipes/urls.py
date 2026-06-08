from django.urls import path
from recipes import admin
from recipes.views import home, contato, sobre

# dominio/recipes/home
urlpatterns = [
    path('home/', home), # Home
    path('sobre/', sobre), # /sobre/
    path('contato/', contato), # /contato/
]
