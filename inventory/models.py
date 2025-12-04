from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from master.models import Product, Supplier


class PurchaseOrder(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('received', 'Received'),
        ('cancelled', 'Cancelled'),
    ]
    
    po_number = models.CharField(max_length=50, unique=True)
    supplier = models.ForeignKey(Supplier, on_delete=models.PROTECT)
    po_date = models.DateField(default=timezone.now)
    expected_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    
    subtotal = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    discount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    tax = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    
    notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='po_created')
    
    class Meta:
        verbose_name_plural = "Purchase Orders"
        ordering = ['-po_date', '-created_at']
    
    def __str__(self):
        return f"{self.po_number} - {self.supplier.name}"
    
    def calculate_total(self):
        self.subtotal = sum(item.total_price for item in self.items.all())
        self.total = self.subtotal - self.discount + self.tax
        self.save()


class PurchaseOrderItem(models.Model):
    purchase_order = models.ForeignKey(PurchaseOrder, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.IntegerField(default=1)
    unit_price = models.DecimalField(max_digits=15, decimal_places=2)
    total_price = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    
    received_quantity = models.IntegerField(default=0)
    notes = models.CharField(max_length=200, blank=True)
    
    class Meta:
        verbose_name_plural = "Purchase Order Items"
    
    def __str__(self):
        return f"{self.product.product_name} - {self.quantity}"
    
    def save(self, *args, **kwargs):
        self.total_price = self.quantity * self.unit_price
        super().save(*args, **kwargs)
        self.purchase_order.calculate_total()


class StockIn(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    receipt_number = models.CharField(max_length=50, unique=True)
    purchase_order = models.ForeignKey(PurchaseOrder, on_delete=models.SET_NULL, null=True, blank=True)
    supplier = models.ForeignKey(Supplier, on_delete=models.PROTECT)
    receipt_date = models.DateField(default=timezone.now)
    invoice_number = models.CharField(max_length=50, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    
    total_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='stockin_created')
    
    class Meta:
        verbose_name_plural = "Stock In"
        ordering = ['-receipt_date', '-created_at']
    
    def __str__(self):
        return f"{self.receipt_number} - {self.supplier.name}"
    
    def calculate_total(self):
        self.total_amount = sum(item.total_price for item in self.items.all())
        self.save()


class StockInItem(models.Model):
    stock_in = models.ForeignKey(StockIn, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    batch_number = models.CharField(max_length=50)
    expired_date = models.DateField()
    quantity = models.IntegerField(default=1)
    unit_price = models.DecimalField(max_digits=15, decimal_places=2)
    total_price = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    
    notes = models.CharField(max_length=200, blank=True)
    
    class Meta:
        verbose_name_plural = "Stock In Items"
    
    def __str__(self):
        return f"{self.product.product_name} - Batch: {self.batch_number}"
    
    def save(self, *args, **kwargs):
        self.total_price = self.quantity * self.unit_price
        super().save(*args, **kwargs)
        self.stock_in.calculate_total()
        
        # Update stock batch
        if self.stock_in.status == 'completed':
            StockBatch.objects.create(
                product=self.product,
                batch_number=self.batch_number,
                expired_date=self.expired_date,
                quantity=self.quantity,
                unit_price=self.unit_price,
                stock_in_item=self
            )


class StockBatch(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='batches')
    batch_number = models.CharField(max_length=50)
    expired_date = models.DateField()
    quantity = models.IntegerField(default=0)
    unit_price = models.DecimalField(max_digits=15, decimal_places=2)
    
    stock_in_item = models.ForeignKey(StockInItem, on_delete=models.SET_NULL, null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Stock Batches"
        ordering = ['expired_date', 'created_at']
    
    def __str__(self):
        return f"{self.product.product_code} - Batch: {self.batch_number} - Qty: {self.quantity}"
    
    @property
    def is_expired(self):
        return self.expired_date < timezone.now().date()
    
    @property
    def days_to_expire(self):
        delta = self.expired_date - timezone.now().date()
        return delta.days


class StockOpname(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    opname_number = models.CharField(max_length=50, unique=True)
    opname_date = models.DateField(default=timezone.now)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    
    notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='opname_created')
    
    class Meta:
        verbose_name_plural = "Stock Opname"
        ordering = ['-opname_date', '-created_at']
    
    def __str__(self):
        return f"{self.opname_number} - {self.opname_date}"


class StockOpnameItem(models.Model):
    stock_opname = models.ForeignKey(StockOpname, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    batch = models.ForeignKey(StockBatch, on_delete=models.SET_NULL, null=True, blank=True)
    
    system_quantity = models.IntegerField(default=0, help_text="Qty in system")
    physical_quantity = models.IntegerField(default=0, help_text="Actual qty counted")
    difference = models.IntegerField(default=0)
    
    notes = models.CharField(max_length=200, blank=True)
    
    class Meta:
        verbose_name_plural = "Stock Opname Items"
    
    def __str__(self):
        return f"{self.product.product_name} - Diff: {self.difference}"
    
    def save(self, *args, **kwargs):
        self.difference = self.physical_quantity - self.system_quantity
        super().save(*args, **kwargs)


class StockAdjustment(models.Model):
    TYPE_CHOICES = [
        ('in', 'Stock In'),
        ('out', 'Stock Out'),
    ]
    
    REASON_CHOICES = [
        ('damaged', 'Damaged'),
        ('expired', 'Expired'),
        ('lost', 'Lost'),
        ('found', 'Found'),
        ('return', 'Return'),
        ('opname', 'Stock Opname Adjustment'),
        ('other', 'Other'),
    ]
    
    adjustment_number = models.CharField(max_length=50, unique=True)
    adjustment_date = models.DateField(default=timezone.now)
    adjustment_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    reason = models.CharField(max_length=20, choices=REASON_CHOICES)
    
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    batch = models.ForeignKey(StockBatch, on_delete=models.SET_NULL, null=True, blank=True)
    quantity = models.IntegerField()
    
    notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='adjustment_created')
    
    class Meta:
        verbose_name_plural = "Stock Adjustments"
        ordering = ['-adjustment_date', '-created_at']
    
    def __str__(self):
        return f"{self.adjustment_number} - {self.product.product_name} ({self.adjustment_type})"
    
    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        
        # Update batch quantity
        if is_new and self.batch:
            if self.adjustment_type == 'in':
                self.batch.quantity += self.quantity
            else:
                self.batch.quantity -= self.quantity
            self.batch.save()


class CurrentStock(models.Model):
    """View model for current stock summary"""
    product = models.OneToOneField(Product, on_delete=models.CASCADE, primary_key=True)
    total_quantity = models.IntegerField(default=0)
    total_batches = models.IntegerField(default=0)
    expired_quantity = models.IntegerField(default=0)
    near_expiry_quantity = models.IntegerField(default=0)
    
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Current Stock"
        ordering = ['product__product_name']
    
    def __str__(self):
        return f"{self.product.product_name} - Qty: {self.total_quantity}"
    
    @classmethod
    def update_stock(cls, product):
        """Update stock summary for a product"""
        batches = StockBatch.objects.filter(product=product, quantity__gt=0)
        total_qty = sum(b.quantity for b in batches)
        total_batches = batches.count()
        
        today = timezone.now().date()
        expired_qty = sum(b.quantity for b in batches if b.expired_date < today)
        near_expiry_qty = sum(b.quantity for b in batches if 0 <= (b.expired_date - today).days <= 90)
        
        stock, created = cls.objects.get_or_create(product=product)
        stock.total_quantity = total_qty
        stock.total_batches = total_batches
        stock.expired_quantity = expired_qty
        stock.near_expiry_quantity = near_expiry_qty
        stock.save()
        
        return stock
