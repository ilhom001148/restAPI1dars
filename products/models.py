from django.db import models

class Product(models.Model):
    brand=models.CharField(max_length=50)
    title=models.CharField(max_length=50)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    # product_image=models.ImageField(upload_to='product_images/',null=True,blank=True)
    desc=models.TextField()

    def __str__(self):
        return self.title


