from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('about/', views.about, name='about'),

    path('contact/', views.contact, name='contact'),

    path('consignment/', views.consignment,
         name='consignment'),

    path('support/', views.support, name='support'),

    path('collection/<str:category>/',
         views.collection, name='collection'),

    path('product/<str:category>/<int:product_id>/',
         views.product_details, name='product_details'),

]