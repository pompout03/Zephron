from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children')
    icon = models.ImageField(upload_to='categories/icons/', blank=True, null=True)
    description = models.TextField(blank=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def __str__(self):
        return self.name
    
    def get_product_count(self):
        """Get total product count including subcategories"""
        count = self.products.count()
        for child in self.children.all():
            count += child.get_product_count()
        return count
    
    def get_full_path(self):
        """Get full category path for breadcrumbs"""
        if self.parent:
            return f"{self.parent.get_full_path()} > {self.name}"
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

class Supplier(models.Model):
    name = models.CharField(max_length=200)
    contact_name = models.CharField(max_length=200, blank=True)
    email = models.EmailField(blank=True)
    contact_phone = models.CharField(max_length=50, blank=True)
    address = models.TextField(blank=True)
    website = models.URLField(blank=True)
    
    def __str__(self):
        return self.name
    
    def get_product_count(self):
        """Get number of products from this supplier"""
        return self.products.count()

class Product(models.Model):
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE, null=True, blank=True)
    supplier = models.ForeignKey(Supplier, related_name='products', on_delete=models.SET_NULL, null=True, blank=True)
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, blank=True, null=True) # Ensure slug exists
    description = models.TextField(blank=True)
    
    # Pricing
    regular_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00) # Renamed from price
    sale_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    cost_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    
    # Inventory & Id
    sku = models.CharField(max_length=50, unique=True, null=True, blank=True)
    barcode = models.CharField(max_length=100, blank=True, default='')
    stock = models.PositiveIntegerField(default=50)
    track_stock = models.BooleanField(default=True)
    low_stock_threshold = models.PositiveIntegerField(default=5)
    
    image = models.ImageField(upload_to='products/%Y/%m/%d', blank=True) # Keeping primary image for backward compatibility
    available = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True, null=True) # Added updated field

    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
        
    @property
    def price(self):
        """Helper to return sale_price if active, else regular_price"""
        if self.sale_price and self.sale_price > 0:
            return self.sale_price
        return self.regular_price

class ProductImage(models.Model):
    product = models.ForeignKey(Product, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='products/gallery/%Y/%m/')
    alt_text = models.CharField(max_length=200, blank=True)
    is_thumbnail = models.BooleanField(default=False)

    def __str__(self):
        return f"Image for {self.product.name}"

class ProductVariant(models.Model):
    product = models.ForeignKey(Product, related_name='variants', on_delete=models.CASCADE)
    name = models.CharField(max_length=50) # e.g. Size, Color
    value = models.CharField(max_length=50) # e.g. XL, Red
    price_adjustment = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    stock = models.PositiveIntegerField(default=0)
    
    def __str__(self):
        return f"{self.product.name} - {self.value}"

class Attribute(models.Model):
    """Global product attributes like Color, Size, Material"""
    TYPE_CHOICES = (
        ('select', 'Select'),
        ('color', 'Color'),
        ('text', 'Text'),
    )
    
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='select')
    created = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def get_term_count(self):
        """Get number of terms for this attribute"""
        return self.terms.count()


class AttributeTerm(models.Model):
    """Terms/values for attributes (e.g., Red, Blue for Color attribute)"""
    attribute = models.ForeignKey(Attribute, related_name='terms', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    slug = models.SlugField()
    color_value = models.CharField(max_length=7, blank=True, help_text="Hex color code for color swatches (e.g., #FF0000)")
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['order', 'name']
        unique_together = ('attribute', 'slug')
    
    def __str__(self):
        return f"{self.attribute.name}: {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
