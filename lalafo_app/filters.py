from django_filters import filterset, FilterSet
from .models import Product


class ProductFilter(FilterSet):
    class Meta:
        model= Product
        fields = {
            'product_type': ['exact'],
            'price':['gt','lt']
       }