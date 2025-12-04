from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Categories"
    
    def __str__(self):
        return self.name


class DrugClass(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Drug Classes"
    
    def __str__(self):
        return self.name


class NarcoticClass(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Narcotic Classes"
    
    def __str__(self):
        return self.name


class Manufacturer(models.Model):
    name = models.CharField(max_length=200, unique=True)
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    
    class Meta:
        verbose_name_plural = "Manufacturers"
    
    def __str__(self):
        return self.name


class Supplier(models.Model):
    name = models.CharField(max_length=200, unique=True)
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    contact_person = models.CharField(max_length=100, blank=True)
    
    class Meta:
        verbose_name_plural = "Suppliers"
    
    def __str__(self):
        return self.name


class DosageForm(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Dosage Forms"
    
    def __str__(self):
        return self.name


class StorageLocation(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Storage Locations"
    
    def __str__(self):
        return self.name


class StorageTemperature(models.Model):
    name = models.CharField(max_length=100, unique=True)
    min_temp = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    max_temp = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    description = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Storage Temperatures"
    
    def __str__(self):
        return self.name


class Unit(models.Model):
    name = models.CharField(max_length=50, unique=True)
    abbreviation = models.CharField(max_length=10)
    
    class Meta:
        verbose_name_plural = "Units"
    
    def __str__(self):
        return f"{self.name} ({self.abbreviation})"


class Product(models.Model):
    # Product Identity
    product_code = models.CharField(max_length=50, unique=True)
    product_name = models.CharField(max_length=200)
    generic_name = models.CharField(max_length=200, blank=True)
    brand_name = models.CharField(max_length=200, blank=True)
    
    # Classification
    drug_class = models.ForeignKey(DrugClass, on_delete=models.SET_NULL, null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Supplier & Manufacturer
    manufacturer = models.ForeignKey(Manufacturer, on_delete=models.SET_NULL, null=True, blank=True)
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Specification
    dosage_form = models.ForeignKey(DosageForm, on_delete=models.SET_NULL, null=True, blank=True)
    strength_dosage = models.CharField(max_length=100, blank=True)
    
    # Storage
    storage_location = models.ForeignKey(StorageLocation, on_delete=models.SET_NULL, null=True, blank=True)
    storage_temperature = models.ForeignKey(StorageTemperature, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Units
    purchase_unit = models.ForeignKey(Unit, on_delete=models.SET_NULL, null=True, blank=True, related_name='product_purchase_unit')
    sales_unit = models.ForeignKey(Unit, on_delete=models.SET_NULL, null=True, blank=True, related_name='product_sales_unit')
    unit_conversion = models.DecimalField(max_digits=10, decimal_places=2, default=1, help_text="1 purchase unit = X sales unit")
    
    # Pricing
    net_price = models.DecimalField(max_digits=15, decimal_places=2, default=0, verbose_name="Net Price (HNA)")
    margin_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0, verbose_name="Margin (%)")
    selling_price = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    minimum_price = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    maximum_price = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    
    # Stock
    minimum_stock = models.IntegerField(default=0)
    maximum_stock = models.IntegerField(default=0)
    reorder_point = models.IntegerField(default=0)
    
    # Regulation
    requires_prescription = models.BooleanField(default=False)
    controlled_substance = models.BooleanField(default=False)
    narcotic_class = models.ForeignKey(NarcoticClass, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Product Information
    product_description = models.TextField(blank=True)
    indication = models.TextField(blank=True)
    contraindication = models.TextField(blank=True)
    side_effects = models.TextField(blank=True)
    usage_instructions = models.TextField(blank=True)
    
    # Identification
    barcode = models.CharField(max_length=100, blank=True, unique=True, null=True)
    tags = models.CharField(max_length=200, blank=True, help_text="Separate with commas")
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='product_created')
    
    class Meta:
        verbose_name_plural = "Products"
        ordering = ['product_name']
    
    def __str__(self):
        return f"{self.product_code} - {self.product_name}"
    
    def save(self, *args, **kwargs):
        # Auto calculate selling price from net price + margin
        if self.net_price and self.margin_percent:
            self.selling_price = self.net_price * (1 + self.margin_percent / 100)
        super().save(*args, **kwargs)
