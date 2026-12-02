from django.db import models

# Create your models here.
class Category(models.Model):
    category_slug = models.SlugField(unique=True, null=True, blank=True)
    category_name = models.CharField(max_length=200, null=True, blank=True)
    category_description = models.TextField(null=True, blank=True)
    def __str__(self):
        return self.category_name
class Color(models.Model):
    color_name = models.CharField(max_length=200, null=True, blank=True)
    def __str__(self):
        return self.color_name
# Elementi - pakete, sherbim, produkt
class Item(models.Model):
    item_slug = models.SlugField(unique=True, null=True, blank=True)
    item_name = models.CharField(max_length=200, null=True, blank=True)
    item_description = models.TextField(null=True, blank=True)
    item_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    item_image = models.ImageField(upload_to='item_images/')
    # Many -to - one
    item_category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
    # Many - to - many
    item_colors = models.ManyToManyField(Color, blank=True)
    def __str__(self):
        return self.item_name

    
class Product(models.Model):
    product_slug = models.SlugField(unique=True, null=True, blank=True)
    name = models.CharField(max_length=200, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    product_category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
    product_image = models.ImageField(upload_to='product_images/', null=True, blank=True)
    def __str__(self):
        return self.name

class Review(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    reviewer_name = models.CharField(max_length=100)

    rating = models.PositiveIntegerField(
        choices=[
            (1, '1 ⭐'),
            (2, '2 ⭐'),
            (3, '3 ⭐'),
            (4, '4 ⭐'),
            (5, '5 ⭐'),
        ]
    )

    comment = models.TextField()

    is_approved = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.reviewer_name} - {self.product.name} - {self.rating} ⭐"

class Contact(models.Model):
    contact_name = models.CharField(max_length=200, null=True, blank=True)
    contact_email = models.EmailField(null=True,blank=True)
    contact_phone = models.CharField(max_length=30, null=True, blank=True)
    contact_address = models.CharField(max_length=255, null=True, blank=True)
    contact_order = models.CharField(max_length=200, null=True, blank=True)
    contact_comment = models.TextField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    def __str__(self):
        return f"{self.contact_name} - {self.contact_email}"


class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    address = models.CharField(max_length=255)
    quantity = models.PositiveIntegerField(default=1)
    comment = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.product.name}"
