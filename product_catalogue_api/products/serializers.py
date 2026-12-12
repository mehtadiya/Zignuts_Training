from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
        extra_kwargs = {
            'name': {
                'error_messages': {'blank': 'Product name cannot be empty.'}
            },
            'category':{
                'error_messages': {'blank': 'Category cannot be empty.'}

            },
            'stock_quantity': {
                'min_value': 0,
                'error_messages': {'min_value': 'Stock quantity cannot be negative.'}
            },
        }

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than zero.")
        return value