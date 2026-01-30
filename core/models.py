from django.db import models

# Create your models here.

class Product(models.Model):
    CATEGORY_CHOICES = (
        ("smartphones", "Telefonlar"),
        ("kitchen", "Oshxona"),
        ("clothes", "Kiyimlar"),
    )

    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    image = models.URLField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
