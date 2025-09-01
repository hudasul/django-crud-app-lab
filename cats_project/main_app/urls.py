from django.urls import path
from . import views

urlpatterns = [
   path('home/', views.home, name='home_page'), 
   path('cats/index/',views.allCats, name='cats_list'),
   path('cats/detail/<int:pk>/', views.cat_details, name='cat_details'),
   path('cats/create/', views.create_cat, name='create_cat'),
   path('cats/update/<int:pk>/', views.cat_update, name='cat_update'),
   path('cats/delete/<int:pk>/', views.cat_delete, name='cat_delete'),
   path('vets/index/', views.allVets, name='vets_list'),
   path('vets/detail/<int:pk>/', views.vet_details, name='vet_details'),
   path('vets/create/', views.vet_create, name='create_vet'),
   path('vets/update/<int:pk>/', views.vet_update, name='vet_update'),
   path('vets/delete/<int:pk>/', views.vet_delete, name='vet_delete'),
   path("auth/signup",views.SignUpView.as_view(), name="signup")


]
