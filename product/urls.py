from django.urls import path
from .views import list_product, detail_product, create_product, update_product, create_update_detail_delete

urlpatterns = [
    path('list/', list_product),
    path('detail/<int:pk>', detail_product),
    path('update/<int:pk>', update_product),
    path('create', create_product),
    path('fbv/', create_update_detail_delete), 
]

