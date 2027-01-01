from django.db import models
from django.core.validators import MinValueValidator


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


class Product(models.Model):

    CONDITION_CHOICES = [
        ('Like New', 'Like New'),
        ('Excellent', 'Excellent'),
        ('Good', 'Good'),
        ('Fair', 'Fair'),
    ]

    name = models.CharField(max_length=200)

    designer = models.CharField(max_length=100)

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products'
    )

    product_type = models.CharField(max_length=100)

    description = models.TextField()

    condition = models.CharField(
        max_length=20,
        choices=CONDITION_CHOICES
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )

    product_code = models.CharField(
        max_length=50,
        unique=True
    )

    size = models.CharField(
        max_length=50,
        blank=True
    )

    color = models.CharField(
        max_length=50,
        blank=True
    )

    material = models.CharField(
        max_length=100,
        blank=True
    )

    model = models.CharField(
        max_length=100,
        blank=True
    )

    year = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    included_accessories = models.TextField(
        blank=True
    )

    condition_notes = models.TextField(
        blank=True
    )

    is_active = models.BooleanField(default=True)

    in_stock = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class ProductImage(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(
        upload_to='products/'
    )

    is_primary = models.BooleanField(default=False)

    def __str__(self):
        return self.product.name