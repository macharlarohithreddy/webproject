from django.db import models
from django.contrib.auth.models import User

DISTRICT_CHOICES = (
    ('hyderabad', 'Hyderabad'),
    ('karimnagar', 'Karimnagar'),
    ('warangal', 'Warangal'),
    ('nizamabad', 'Nizamabad'),
    ('khammam', 'Khammam'),
    ('adilabad', 'Adilabad'),
    ('medchal', 'Medchal'),
    ('ranga reddy', 'Ranga Reddy'),
    ('jagtial', 'Jagtial'),

)

CATEGORY_CHOICES=(
    ('CR','Curd'),
    ('ML' ,'Milk'),
    ('LS', 'Lassi'),
    ('MS', 'Milkshake'),
    ('PN', 'Panner'),
    ('GH', 'Ghee'),
    ('CZ', 'Cheese'),
    ('IC', 'Ice-Cream'),
)


class Product(models.Model):
    title = models.CharField(max_length=100)
    selling_price = models.FloatField()
    discounted_price = models.FloatField()
    description = models.TextField()
    composition = models.TextField(default='')
    prodapp = models.TextField(default='')
    category = models.CharField(choices= CATEGORY_CHOICES, max_length=2)
    product_image= models.ImageField(upload_to='product')

    def __str__(self):
        return self.title

class Customer(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    locality = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    zipcode = models.IntegerField()
    mobile = models.IntegerField()
    district = models.CharField(choices=DISTRICT_CHOICES, max_length=50)
    def __str__(self):
        return self.name
    

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    @property
    def total_cost(self):
        return self.quantity * self.product.discounted_price

class Wishlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
