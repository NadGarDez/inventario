from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('products/', views.products, name='products'),
    path('search/', views.search, name='search'),
    path('selling/', views.selling, name='selling'),
    path('reports/', views.reports, name='reports')
]
