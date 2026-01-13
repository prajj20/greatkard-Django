from django.db import models
from django.urls import reverse
# Create your models here.
class Category(models.Model):
    category_name = models.CharField(max_length=50,unique=True)
    slug =models.SlugField(max_length=50,unique=True)
    description = models.TextField(max_length=255,blank=True)
    cat_image = models.ImageField(upload_to='photos/Categories',blank=True)

    class Meta:
        # When you show this model to humans, call it category instead of Category
        verbose_name = 'category'
        # Categories (plural)
        verbose_name_plural = 'categories'
        # this function will bring the  url of that particular category
    def get_url(self):
        # this is name which takes from url for that particular function
        return reverse('product_by_category',args=[self.slug]) #menas category slug

    def __str__(self):
        return self.category_name 