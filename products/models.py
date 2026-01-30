from django.db import models

# Create your models here.
class Product(models.Model):
    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    category = models.CharField(max_length=50)
    is_active = models.BooleanField(default=True)  # 👈 SHU

    def __str__(self):
        return self.title


class Product(models.Model):
    CATEGORY_CHOICES = (
        ("phone", "Telefon"),
        ("kitchen", "Oshxona"),
        ("clothes", "Kiyim"),
    )

    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)

