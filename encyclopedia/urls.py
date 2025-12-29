from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),                          # Homepage showing list of entries
    path('wiki/<str:title>/', views.entry, name='entry'),         # Display specific entry
 #   path('search/', views.search, name='search'),                 # Handle search queries
 #   path('create/', views.create, name='create'),                 # Create new entry
    path('edit/<str:title>/', views.edit, name='edit'),           # Edit an existing entry
 #   path('random/', views.random_page, name='random_page'), 
#                # Load a random entry



]

