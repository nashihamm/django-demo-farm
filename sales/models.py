from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.db.models import Sum
from master.models import Product
from inventory.models import StockBatch, CurrentStock
import datetime


class Customer(models.Model):
    CUSTOMER_TYPE_CHOICES = [
        ('regular', 'Regular'),
        ('member', 'Member'),
        ('insurance', 'Insurance'),
    ]
    
    customer_code = models.CharField(max_length=50, unique=True, blank=True)
    name = models.CharField(max_length=200)
    customer_type = models.CharField(max_length=20, choices=CUSTOMER_TYPE_CHOICES, default='regular')
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    
    # Insurance info
    insurance_name = models.CharField(max_length=200, blank=True)
    insurance_number = models.CharField(max_length=100, blank=True)
    
    # Member info
    member_since = models.DateField(null=True, blank=True)
    points = models.IntegerField(default=0)
    
    notes = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Customers"
        ordering = ['name']
    
    def __str__(self):
        return f"{self.customer_code} - {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.customer_code:
            # Auto-generate customer code: CUST-YYYYMMDD-XXX
            today = timezone.now().date()
            prefix = f"CUST-{today.strftime('%Y%m%d')}"
            last_cust = Customer.objects.filter(customer_code__startswith=prefix).order_by('-customer_code').first()
            if last_cust:
                last_num = int(last_cust.customer_code.split('-')[-1])
                new_num = last_num + 1
            else:
                new_num = 1
            self.customer_code = f"{prefix}-{new_num:03d}"
        
        super().save(*args, **kwargs)


class Sale(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    PAYMENT_METHOD_CHOICES = [
        ('cash', 'Cash'),
        ('debit', 'Debit Card'),
        ('credit', 'Credit Card'),
        ('qris', 'QRIS'),
        ('transfer', 'Bank Transfer'),
        ('insurance', 'Insurance'),
    ]
    
    sale_number = models.CharField(max_length=50, unique=True, blank=True)
    sale_date = models.DateTimeField(default=timezone.now)
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT, null=True, blank=True)
    
    subtotal = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    discount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    tax = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES, default='cash')
    payment_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    change_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    
    # Prescription info
    has_prescription = models.BooleanField(default=False)
    prescription_number = models.CharField(max_length=100, blank=True)
    doctor_name = models.CharField(max_length=200, blank=True)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='sales_created')
    
    class Meta:
        verbose_name_plural = "Sales"
        ordering = ['-sale_date', '-created_at']
    
    def __str__(self):
        return f"{self.sale_number} - {self.sale_date.strftime('%Y-%m-%d %H:%M')}"
    
    def save(self, *args, **kwargs):
        if not self.sale_number:
            # Auto-generate sale number: INV-YYYYMMDD-XXX
            today = timezone.now().date()
            prefix = f"INV-{today.strftime('%Y%m%d')}"
            last_sale = Sale.objects.filter(sale_number__startswith=prefix).order_by('-sale_number').first()
            if last_sale:
                last_num = int(last_sale.sale_number.split('-')[-1])
                new_num = last_num + 1
            else:
                new_num = 1
            self.sale_number = f"{prefix}-{new_num:03d}"
        
        super().save(*args, **kwargs)
    
    def calculate_total(self):
        """Calculate totals"""
        self.subtotal = sum(item.total_price for item in self.items.all())
        self.total = self.subtotal - self.discount + self.tax
        self.change_amount = self.payment_amount - self.total if self.payment_amount > self.total else 0
        self.save()
    
    def complete(self):
        """Complete sale and update inventory"""
        if self.status == 'draft':
            # Check stock availability
            for item in self.items.all():
                current_stock = CurrentStock.objects.filter(product=item.product).first()
                if not current_stock or current_stock.total_quantity < item.quantity:
                    return False, f"Insufficient stock for {item.product.product_name}"
            
            # Update stock for each item
            for item in self.items.all():
                remaining_qty = item.quantity
                
                # Use FIFO - get batches ordered by expired date
                batches = StockBatch.objects.filter(
                    product=item.product,
                    quantity__gt=0
                ).order_by('expired_date', 'created_at')
                
                for batch in batches:
                    if remaining_qty <= 0:
                        break
                    
                    if batch.quantity >= remaining_qty:
                        batch.quantity -= remaining_qty
                        batch.save()
                        remaining_qty = 0
                    else:
                        remaining_qty -= batch.quantity
                        batch.quantity = 0
                        batch.save()
                
                # Update current stock
                CurrentStock.update_stock(item.product)
            
            # Update customer points if member
            if self.customer and self.customer.customer_type == 'member':
                points = int(self.total / 10000)  # 1 point per 10,000
                self.customer.points += points
                self.customer.save()
            
            self.status = 'completed'
            self.save()
            return True, "Sale completed successfully"
        
        return False, "Cannot complete sale"
    
    def cancel(self):
        """Cancel sale and restore inventory"""
        if self.status == 'completed':
            # Restore stock for each item
            for item in self.items.all():
                # Add back to the batch used
                if item.batch:
                    item.batch.quantity += item.quantity
                    item.batch.save()
                    CurrentStock.update_stock(item.product)
            
            # Deduct customer points if member
            if self.customer and self.customer.customer_type == 'member':
                points = int(self.total / 10000)
                self.customer.points -= points
                self.customer.save()
        
        self.status = 'cancelled'
        self.save()
        return True


class SaleItem(models.Model):
    sale = models.ForeignKey(Sale, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    batch = models.ForeignKey(StockBatch, on_delete=models.SET_NULL, null=True, blank=True)
    
    quantity = models.IntegerField(default=1)
    unit_price = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    discount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    total_price = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    
    notes = models.CharField(max_length=200, blank=True)
    
    class Meta:
        verbose_name_plural = "Sale Items"
    
    def __str__(self):
        return f"{self.product.product_name} x {self.quantity}"
    
    def save(self, *args, **kwargs):
        # Auto-fill unit price from product selling price
        if not self.unit_price and self.product:
            self.unit_price = self.product.selling_price
        
        # Auto-select batch (FIFO)
        if not self.batch and self.product:
            batch = StockBatch.objects.filter(
                product=self.product,
                quantity__gte=self.quantity
            ).order_by('expired_date', 'created_at').first()
            if batch:
                self.batch = batch
        
        self.total_price = (self.quantity * self.unit_price) - self.discount
        super().save(*args, **kwargs)
        self.sale.calculate_total()


class Prescription(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('dispensed', 'Dispensed'),
    ]
    
    prescription_number = models.CharField(max_length=100, unique=True, blank=True)
    prescription_date = models.DateField(default=timezone.now)
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT)
    doctor_name = models.CharField(max_length=200)
    doctor_license = models.CharField(max_length=100, blank=True)
    
    diagnosis = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Link to sale when dispensed
    sale = models.ForeignKey(Sale, on_delete=models.SET_NULL, null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='prescriptions_created')
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='prescriptions_approved')
    
    class Meta:
        verbose_name_plural = "Prescriptions"
        ordering = ['-prescription_date', '-created_at']
    
    def __str__(self):
        return f"{self.prescription_number} - {self.customer.name}"
    
    def save(self, *args, **kwargs):
        if not self.prescription_number:
            # Auto-generate prescription number: RX-YYYYMMDD-XXX
            today = timezone.now().date()
            prefix = f"RX-{today.strftime('%Y%m%d')}"
            last_rx = Prescription.objects.filter(prescription_number__startswith=prefix).order_by('-prescription_number').first()
            if last_rx:
                last_num = int(last_rx.prescription_number.split('-')[-1])
                new_num = last_num + 1
            else:
                new_num = 1
            self.prescription_number = f"{prefix}-{new_num:03d}"
        
        super().save(*args, **kwargs)
    
    def approve(self, user):
        """Approve prescription"""
        if self.status == 'pending':
            self.status = 'approved'
            self.approved_by = user
            self.save()
            return True
        return False
    
    def reject(self):
        """Reject prescription"""
        if self.status == 'pending':
            self.status = 'rejected'
            self.save()
            return True
        return False


class PrescriptionItem(models.Model):
    prescription = models.ForeignKey(Prescription, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.IntegerField(default=1)
    dosage_instructions = models.TextField(help_text="e.g., 3x sehari 1 tablet sesudah makan")
    duration_days = models.IntegerField(default=7, help_text="Duration in days")
    
    notes = models.CharField(max_length=200, blank=True)
    
    class Meta:
        verbose_name_plural = "Prescription Items"
    
    def __str__(self):
        return f"{self.product.product_name} x {self.quantity}"
