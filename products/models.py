from django.db import models
from django.utils.text import slugify
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator


User = get_user_model()


class Category(models.Model):
    name = models.CharField(max_length=60,unique=True)
    slug = models.SlugField(max_length=60,unique=True,blank=True)
    description = models.CharField(max_length=200)
    image = models.ImageField(upload_to='photos/categories' , default='default.jpg')
    
    
    def __str__(self):
        return self.name
    
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Product(models.Model):
    
    name = models.CharField(max_length=30,unique=True)
    description = models.CharField(max_length=200)
    category = models.ForeignKey(Category,on_delete=models.SET_NULL ,blank=True,null=True)
    price = models.CharField(max_length=30)
    slug = models.SlugField(max_length=60,unique=True,blank=True)
    stock = models.PositiveIntegerField(default=0)
    is_found = models.BooleanField(default=False)
    image = models.ImageField(upload_to='photos/products', default='default.jpg')
    
    
    def __str__(self):
        return self.name
    
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Review(models.Model):
    
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    rating = models.IntegerField(default=0, validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return str(self.rating)
    
    class Meta:
        unique_together = [['user', 'product']]