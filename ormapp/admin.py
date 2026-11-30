from django.contrib import admin
from .models import Customer, Restaurant, MenuItem, FoodOrder, OrderItem

admin.site.register(Customer)
admin.site.register(Restaurant)
admin.site.register(MenuItem)
admin.site.register(FoodOrder)
admin.site.register(OrderItem)