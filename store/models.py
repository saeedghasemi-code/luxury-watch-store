from django.db import models
from django.utils.text import slugify
from django.conf import settings


class TimestampMixin(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class SluggedMixinModel(models.Model):
    slug = models.SlugField(unique=True, blank=True, allow_unicode=True)

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        if not self.slug:
            if hasattr(self, 'title'):
                self.slug = slugify(self.title, allow_unicode=True)
            elif hasattr(self, 'name'):
                self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)


class Brand(models.Model):
    name = models.CharField(max_length=100, unique=True)
    meta_title = models.CharField(max_length=150, blank=True)
    meta_discription = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Product(TimestampMixin, SluggedMixinModel):
    # foreign key
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name='products')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=15, decimal_places=2)
    is_discount = models.BooleanField(default=False)
    is_available = models.BooleanField(default=True)
    is_special = models.BooleanField(default=False)

    GENDER_CHOICES = (
        ('M', 'مردانه'),
        ('F', 'زنانه'),
        ('U', 'یونیسکس'),
    )
    ORIGIN_CHOICES = (
        ('CH', 'سوییس'),
        ('JP', 'ژاپن'),
        ('DE', 'آلمان'),
        ('OT', 'سایر'),
    )
    STRAP_MATERIAL_CHOICES = (
        ('LE', 'چرم'),
        ('ST', 'استیل'),
        ('RU', 'لاستیک'),
        ('OT', 'سایر'),
    )
    USAGE_CHOICES = (
        ('SP', 'ورزشی'),
        ('CL', 'کلاسیک'),
        ('CA', 'کژوال'),
        ('OT', 'سایر'),
    )
    DESIGN_CHOICES = (
        ('MI', 'مینیمال'),
        ('LU', 'لوکس'),
        ('SP', 'ورزشی'),
        ('OT', 'سایر'),
    )
    ENGINE_CHOICES = (
        ('QT', 'کوارتز'),
        ('AU', 'اتوماتیک'),
        ('ME', 'مکانیکی'),
    )

    gender = models.CharField(max_length=2, choices=GENDER_CHOICES)
    origin = models.CharField(max_length=2, choices=ORIGIN_CHOICES)
    strap_material = models.CharField(max_length=2, choices=STRAP_MATERIAL_CHOICES)
    usage = models.CharField(max_length=2, choices=USAGE_CHOICES)
    design = models.CharField(max_length=2, choices=DESIGN_CHOICES)
    engine = models.CharField(max_length=2, choices=ENGINE_CHOICES)
    main_image = models.ImageField(upload_to='products/', blank=True, null=True)
    features = models.JSONField(default=dict, blank=True)
    is_luxury = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    meta_title = models.CharField(max_length=150, blank=True)
    meta_description = models.TextField(blank=True)
    stash = models.PositiveIntegerField(default=0)
    click_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/gallery/')

    def __str__(self):
        return f"Image for {self.product.title}"


class ProductColor(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='colors')
    title = models.CharField(max_length=50)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title, allow_unicode=True)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.product.title} - {self.title}"


class Comment(TimestampMixin):
    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='comments')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='comments')
    body = models.TextField()

    def __str__(self):
        return f"Comment by {self.customer} on {self.product}"


class Wishlist(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='wishlist')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='wishlisted_by')
    create_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product')

    def __str__(self):
        return f"{self.user.username} - {self.product.title}"