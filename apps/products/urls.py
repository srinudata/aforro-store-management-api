from django.urls import path

from .views import CreateProductAPIView, ProductListAPIView


urlpatterns = [
    path("api/products/", ProductListAPIView.as_view(), name="product-list"),
    path("api/products/create/", CreateProductAPIView.as_view(), name="product-create")
]
