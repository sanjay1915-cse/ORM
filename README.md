# Ex02 Django ORM Web Application
## Date: 30-11-2026

## AIM
To develop a Django application to manage an online food delivery platform like Zomato/Swiggy using Object Relational Mapping (ORM).



## ENTITY RELATIONSHIP DIAGRAM

```text
CUSTOMER (1) -------- (M) FOOD_ORDER
RESTAURANT (1) ------ (M) FOOD_ORDER
RESTAURANT (1) ------ (M) MENU_ITEM
FOOD_ORDER (1) ------ (M) ORDER_ITEM
MENU_ITEM (1) ------- (M) ORDER_ITEM
```

**Entities:**
1. CUSTOMER
2. RESTAURANT
3. MENU_ITEM
4. FOOD_ORDER
5. ORDER_ITEM


## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM

### 1.models.py
```python
from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name


class Restaurant(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()

    def __str__(self):
        return self.name


class FoodOrder(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE)
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50)

    def __str__(self):
        return str(self.id)


class OrderItem(models.Model):
    order = models.ForeignKey(FoodOrder, on_delete=models.CASCADE)
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return self.menu_item.name
```

### 2. admin.py

```python
from django.contrib import admin
from .models import Customer, Restaurant, MenuItem, FoodOrder, OrderItem

admin.site.register(Customer)
admin.site.register(Restaurant)
admin.site.register(MenuItem)
admin.site.register(FoodOrder)
admin.site.register(OrderItem)
```


## OUTPUT

<img width="1853" height="902" alt="Admin Dashboard" src="https://github.com/user-attachments/assets/47cb0d4e-b757-4a37-8cec-376202844738" />



## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully
