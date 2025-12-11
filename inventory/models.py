from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.db.models import Sum, Count
from master.models import Product, Supplier
import datetime


class PurchaseOrder(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('received', 'Received'),
        ('cancelled', 'Cancelled'),
    ]
    
    po_number = models.CharField(max_length=50, unique=True, blank=True)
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
    
    def save(self, *args, **kwargs):
        if not self.po_number:
            # Auto-generate PO number: PO-YYYYMMDD-XXX
            today = timezone.now().date()
            prefix = f"PO-{today.strftime('%Y%m%d')}"
            last_po = PurchaseOrder.objects.filter(po_number__startswith=prefix).order_by('-po_number').first()
            if last_po:
                last_num = int(last_po.po_number.split('-')[-1])
                new_num = last_num + 1
            else:
                new_num = 1
            self.po_number = f"{prefix}-{new_num:03d}"
        
        # Auto set expected date (7 days from PO date)
        if not self.expected_date:
            self.expected_date = self.po_date + datetime.timedelta(days=7)
        
        super().save(*args, **kwargs)
    
    def calculate_total(self):
        self.subtotal = sum(item.total_price for item in self.items.all())
        self.total = self.subtotal - self.discount + self.tax
        self.save()
    
    def submit(self):
        """Quick action: Submit PO"""
        if self.status == 'draft':
            self.status = 'submitted'
            self.save()
            return True
        return False
    
    def approve(self):
        """Quick action: Approve PO"""
        if self.status == 'submitted':
            self.status = 'approved'
            self.save()
            return True
        return False
    
    def cancel(self):
        """Quick action: Cancel PO"""
        if self.status in ['draft', 'submitted']:
            self.status = 'cancelled'
            self.save()
            return True
        return False


class PurchaseOrderItem(models.Model):
    purchase_order = models.ForeignKey(PurchaseOrder, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.IntegerField(default=1)
    unit_price = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    total_price = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    
    received_quantity = models.IntegerField(default=0)
    notes = models.CharField(max_length=200, blank=True)
    
    class Meta:
        verbose_name_plural = "Purchase Order Items"
    
    def __str__(self):
        return f"{self.product.product_name} - {self.quantity}"
    
    def save(self, *args, **kwargs):
        # Auto-fill unit price from product's net price
        if not self.unit_price and self.product:
            self.unit_price = self.product.net_price
        
        self.total_price = self.quantity * self.unit_price
        super().save(*args, **kwargs)
        self.purchase_order.calculate_total()


class StockIn(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    receipt_number = models.CharField(max_length=50, unique=True, blank=True)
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
    
    def save(self, *args, **kwargs):
        if not self.receipt_number:
            # Auto-generate receipt number: RCV-YYYYMMDD-XXX
            today = timezone.now().date()
            prefix = f"RCV-{today.strftime('%Y%m%d')}"
            last_rcv = StockIn.objects.filter(receipt_number__startswith=prefix).order_by('-receipt_number').first()
            if last_rcv:
                last_num = int(last_rcv.receipt_number.split('-')[-1])
                new_num = last_num + 1
            else:
                new_num = 1
            self.receipt_number = f"{prefix}-{new_num:03d}"
        
        super().save(*args, **kwargs)
    
    def calculate_total(self):
        self.total_amount = sum(item.total_price for item in self.items.all())
        self.save()
    
    def complete(self):
        """Quick action: Complete stock in and update inventory"""
        if self.status == 'draft':
            self.status = 'completed'
            self.save()
            
            # Create stock batches for all items
            for item in self.items.all():
                StockBatch.objects.create(
                    product=item.product,
                    batch_number=item.batch_number,
                    expired_date=item.expired_date,
                    quantity=item.quantity,
                    unit_price=item.unit_price,
                    stock_in_item=item
                )
                # Update current stock
                CurrentStock.update_stock(item.product)
            
            # Update PO status if linked
            if self.purchase_order and self.purchase_order.status == 'approved':
                self.purchase_order.status = 'received'
                self.purchase_order.save()
            
            return True
        return False
    
    def cancel(self):
        """Quick action: Cancel stock in"""
        if self.status == 'draft':
            self.status = 'cancelled'
            self.save()
            return True
        return False


class StockInItem(models.Model):
    stock_in = models.ForeignKey(StockIn, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    batch_number = models.CharField(max_length=50, help_text="Auto-generated if empty")
    expired_date = models.DateField(help_text="Default: 2 years from today")
    quantity = models.IntegerField(default=1)
    unit_price = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    total_price = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    
    notes = models.CharField(max_length=200, blank=True)
    
    class Meta:
        verbose_name_plural = "Stock In Items"
    
    def __str__(self):
        return f"{self.product.product_name} - Batch: {self.batch_number}"
    
    def save(self, *args, **kwargs):
        # Auto-generate batch number if empty
        if not self.batch_number:
            today = timezone.now().date()
            self.batch_number = f"BATCH-{today.strftime('%Y%m%d')}-{self.product.product_code}"
        
        # Auto-fill unit price from product's net price
        if not self.unit_price and self.product:
            self.unit_price = self.product.net_price
        
        self.total_price = self.quantity * self.unit_price
        super().save(*args, **kwargs)
        self.stock_in.calculate_total()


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
    
    opname_number = models.CharField(max_length=50, unique=True, blank=True)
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
    
    def save(self, *args, **kwargs):
        if not self.opname_number:
            # Auto-generate opname number: OPN-YYYYMMDD-XXX
            today = timezone.now().date()
            prefix = f"OPN-{today.strftime('%Y%m%d')}"
            last_opn = StockOpname.objects.filter(opname_number__startswith=prefix).order_by('-opname_number').first()
            if last_opn:
                last_num = int(last_opn.opname_number.split('-')[-1])
                new_num = last_num + 1
            else:
                new_num = 1
            self.opname_number = f"{prefix}-{new_num:03d}"
        
        super().save(*args, **kwargs)
    
    def complete(self):
        """Quick action: Complete opname and create adjustments"""
        if self.status == 'draft':
            self.status = 'completed'
            self.save()
            
            # Create adjustments for differences
            for item in self.items.all():
                if item.difference != 0:
                    adj_type = 'in' if item.difference > 0 else 'out'
                    StockAdjustment.objects.create(
                        adjustment_date=self.opname_date,
                        adjustment_type=adj_type,
                        reason='opname',
                        product=item.product,
                        batch=item.batch,
                        quantity=abs(item.difference),
                        notes=f"Auto-adjustment from opname {self.opname_number}",
                        created_by=self.created_by
                    )
            
            return True
        return False


class StockOpnameItem(models.Model):
    stock_opname = models.ForeignKey(StockOpname, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    batch = models.ForeignKey(StockBatch, on_delete=models.SET_NULL, null=True, blank=True)
    
    system_quantity = models.IntegerField(default=0, help_text="Auto-filled from current stock")
    physical_quantity = models.IntegerField(default=0, help_text="Actual qty counted")
    difference = models.IntegerField(default=0, editable=False)
    
    notes = models.CharField(max_length=200, blank=True)
    
    class Meta:
        verbose_name_plural = "Stock Opname Items"
    
    def __str__(self):
        return f"{self.product.product_name} - Diff: {self.difference}"
    
    def save(self, *args, **kwargs):
        # Auto-fill system quantity from batch or current stock
        if not self.system_quantity:
            if self.batch:
                self.system_quantity = self.batch.quantity
            else:
                try:
                    current = CurrentStock.objects.get(product=self.product)
                    self.system_quantity = current.total_quantity
                except CurrentStock.DoesNotExist:
                    self.system_quantity = 0
        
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
    
    adjustment_number = models.CharField(max_length=50, unique=True, blank=True)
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
        
        if not self.adjustment_number:
            # Auto-generate adjustment number: ADJ-YYYYMMDD-XXX
            today = timezone.now().date()
            prefix = f"ADJ-{today.strftime('%Y%m%d')}"
            last_adj = StockAdjustment.objects.filter(adjustment_number__startswith=prefix).order_by('-adjustment_number').first()
            if last_adj:
                last_num = int(last_adj.adjustment_number.split('-')[-1])
                new_num = last_num + 1
            else:
                new_num = 1
            self.adjustment_number = f"{prefix}-{new_num:03d}"
        
        super().save(*args, **kwargs)
        
        # Update batch quantity
        if is_new and self.batch:
            if self.adjustment_type == 'in':
                self.batch.quantity += self.quantity
            else:
                self.batch.quantity -= self.quantity
            self.batch.save()
            
            # Update current stock
            CurrentStock.update_stock(self.product)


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
