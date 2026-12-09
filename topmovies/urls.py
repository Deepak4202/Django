from django.urls import path

from topmovies import views

urlpatterns = [
path('home',views.home , name = "home" ),
path('movies_details/<int:id>',views.moviedetails,name="md"),
path('add_movie',views.add_movie,name="add_movie"),
path('edit/<int:id>',views.edit_details,name="edit"),
path('delete/<int:id>', views.delete_movie, name="delete"),
]

