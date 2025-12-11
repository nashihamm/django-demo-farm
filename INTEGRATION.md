# 🔗 Module Integration & Workflow Automation

## 📊 System Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        APOTEK POS SYSTEM                                 │
│                     Complete Integration Flow                            │
└─────────────────────────────────────────────────────────────────────────┘

┌──────────────┐
│   ACCOUNTS   │  User Management & Permissions
│    Module    │  • Users, Roles, Permissions
└──────┬───────┘
       │
       ├─────────────────────────────────────────────────────────┐
       │                                                          │
       ▼                                                          ▼
┌──────────────┐                                          ┌──────────────┐
│    MASTER    │◄─────────────────────────────────────────│  INVENTORY   │
│     DATA     │  Products, Suppliers, Categories         │    Module    │
│    Module    │                                          │              │
└──────┬───────┘                                          └──────┬───────┘
       │                                                          │
       │  ┌───────────────────────────────────────────────────┐  │
       │  │                                                    │  │
       ▼  ▼                                                    ▼  ▼
┌─────────────────────────────────────────────────────────────────────┐
│                          SALES Module                                │
│  • Sales Transactions                                                │
│  • Prescriptions                                                     │
│  • Customers                                                         │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 🔄 Complete Integration Workflow

### 1️⃣ MASTER DATA → INVENTORY → SALES

```
MASTER DATA (Setup)
    │
    ├─ Products ──────────────┐
    ├─ Suppliers ─────────┐   │
    ├─ Categories ────┐   │   │
    └─ Units ─────┐   │   │   │
                  │   │   │   │
                  ▼   ▼   ▼   ▼
              INVENTORY (Stock Management)
                  │
                  ├─ Purchase Order ────► Supplier
                  │   (uses: Product, Supplier, Unit)
                  │
                  ├─ Stock In ──────────► Receive Goods
                  │   (creates: Stock Batch)
                  │   (updates: Current Stock)
                  │
                  ├─ Stock Opname ──────► Physical Count
                  │   (creates: Stock Adjustment)
                  │
                  └─ Current Stock ─────► Real-time Inventory
                      │
                      │
                      ▼
                  SALES (Transactions)
                      │
                      ├─ Check Stock ────► Current Stock
                      │   (FIFO: First In First Out)
                      │
                      ├─ Create Sale ────► Customer
                      │   (uses: Product, Stock Batch)
                      │
                      ├─ Complete Sale ──► Update Stock
                      │   (reduces: Stock Batch quantity)
                      │   (updates: Current Stock)
                      │   (adds: Customer points)
                      │
                      └─ Cancel Sale ────► Restore Stock
                          (restores: Stock Batch quantity)
                          (updates: Current Stock)
                          (deducts: Customer points)
```

---

## 🎯 Auto-Integration Features

### ✅ Automatic Stock Updates

#### When Stock In Completed:
```python
Stock In (Draft) → Complete
    ↓
⚡ AUTO PROCESS:
    1. Create Stock Batch for each item
       - Product
       - Batch Number
       - Expired Date
       - Quantity
       - Unit Price
    
    2. Update Current Stock
       - Total Quantity += Stock In Quantity
       - Total Batches += 1
       - Check Expiry Status
    
    3. Update Purchase Order Status
       - If linked to PO → Status = "Received"
```

#### When Sale Completed:
```python
Sale (Draft) → Complete
    ↓
⚡ AUTO PROCESS:
    1. Check Stock Availability
       - For each item, check Current Stock
       - If insufficient → Error
    
    2. Reduce Stock (FIFO)
       - Get batches ordered by expired_date
       - Deduct quantity from oldest batch first
       - Update Stock Batch quantity
    
    3. Update Current Stock
       - Total Quantity -= Sale Quantity
       - Recalculate totals
    
    4. Update Customer Points (if member)
       - Points += Total / 10,000
       - 1 point per Rp 10,000
```

#### When Sale Cancelled:
```python
Sale (Completed) → Cancel
    ↓
⚡ AUTO PROCESS:
    1. Restore Stock
       - Add quantity back to original batch
       - Update Stock Batch quantity
    
    2. Update Current Stock
       - Total Quantity += Sale Quantity
       - Recalculate totals
    
    3. Deduct Customer Points (if member)
       - Points -= Total / 10,000
```

#### When Stock Opname Completed:
```python
Stock Opname (Draft) → Complete
    ↓
⚡ AUTO PROCESS:
    1. Calculate Differences
       - For each item: Physical - System
    
    2. Create Stock Adjustments
       - If difference > 0 → Stock In
       - If difference < 0 → Stock Out
       - Reason: "opname"
    
    3. Update Stock Batches
       - Adjust quantity based on difference
    
    4. Update Current Stock
       - Recalculate all totals
```

---

## 🔗 Module Dependencies

### Master Module (Foundation)
```
Provides:
  ✓ Product data
  ✓ Supplier data
  ✓ Category data
  ✓ Unit data
  ✓ All master references

Used by:
  → Inventory Module (all models)
  → Sales Module (Product, Customer)
```

### Inventory Module (Stock Management)
```
Depends on:
  ← Master Module (Product, Supplier, Unit)
  ← Accounts Module (User for created_by)

Provides:
  ✓ Stock Batch (with expired date)
  ✓ Current Stock (real-time)
  ✓ Purchase Order tracking
  ✓ Stock movements

Used by:
  → Sales Module (Stock Batch, Current Stock)
```

### Sales Module (Transactions)
```
Depends on:
  ← Master Module (Product)
  ← Inventory Module (Stock Batch, Current Stock)
  ← Accounts Module (User for created_by)

Provides:
  ✓ Sales transactions
  ✓ Customer management
  ✓ Prescription management
  ✓ Revenue tracking

Updates:
  → Inventory Module (Stock Batch, Current Stock)
```

### Accounts Module (Users & Permissions)
```
Provides:
  ✓ User authentication
  ✓ Role-based permissions
  ✓ User profiles
  ✓ Audit trail (created_by)

Used by:
  → All modules (created_by, updated_by)
```

---

## 📋 Data Flow Examples

### Example 1: Complete Purchase to Sale Flow

```
1. PURCHASING STAFF creates Purchase Order
   ├─ Select Supplier: "PT Distributor A"
   ├─ Add Product: "Paracetamol 500mg"
   ├─ Quantity: 100 strips
   ├─ Unit Price: Rp 50,000 (auto from product.net_price)
   └─ Status: Draft

2. PURCHASING STAFF submits PO
   └─ Status: Draft → Submitted

3. APOTEKER approves PO
   └─ Status: Submitted → Approved

4. Supplier delivers goods

5. STAFF GUDANG creates Stock In
   ├─ Link to PO
   ├─ Add Item:
   │  ├─ Product: "Paracetamol 500mg"
   │  ├─ Batch: "BATCH-20241204-PRD001" (auto)
   │  ├─ Expired: 2026-12-31
   │  ├─ Quantity: 100 strips
   │  └─ Unit Price: Rp 50,000 (auto)
   └─ Status: Draft

6. STAFF GUDANG completes Stock In
   ├─ Status: Draft → Completed
   │
   ⚡ AUTO PROCESS:
   ├─ Create Stock Batch:
   │  ├─ Product: Paracetamol 500mg
   │  ├─ Batch: BATCH-20241204-PRD001
   │  ├─ Expired: 2026-12-31
   │  └─ Quantity: 100
   │
   ├─ Update Current Stock:
   │  ├─ Total Quantity: 0 → 100
   │  └─ Total Batches: 0 → 1
   │
   └─ Update PO Status:
      └─ Status: Approved → Received

7. KASIR creates Sale
   ├─ Customer: "Walk-in Customer"
   ├─ Add Item:
   │  ├─ Product: "Paracetamol 500mg"
   │  ├─ Quantity: 2 strips
   │  ├─ Unit Price: Rp 65,000 (auto from product.selling_price)
   │  └─ Batch: BATCH-20241204-PRD001 (auto FIFO)
   ├─ Payment: Cash
   └─ Status: Draft

8. KASIR completes Sale
   ├─ Status: Draft → Completed
   │
   ⚡ AUTO PROCESS:
   ├─ Check Stock: ✓ Available (100 strips)
   │
   ├─ Reduce Stock Batch:
   │  └─ Quantity: 100 → 98
   │
   └─ Update Current Stock:
      └─ Total Quantity: 100 → 98

9. Customer receives:
   ├─ 2 strips Paracetamol 500mg
   ├─ Invoice: INV-20241204-001
   └─ Receipt with batch & expired date
```

### Example 2: Prescription Flow

```
1. KASIR receives prescription from customer
   ├─ Create Prescription
   ├─ Customer: "John Doe"
   ├─ Doctor: "Dr. Smith"
   ├─ Add Items:
   │  ├─ Amoxicillin 500mg x 30 caps
   │  └─ Dosage: "3x sehari 1 kapsul"
   └─ Status: Pending

2. APOTEKER reviews prescription
   ├─ Check drug interactions
   ├─ Verify dosage
   └─ Approve
      └─ Status: Pending → Approved

3. KASIR creates Sale from Prescription
   ├─ Link to Prescription
   ├─ Items auto-filled from prescription
   ├─ Add payment info
   └─ Complete Sale
      │
      ⚡ AUTO PROCESS:
      ├─ Reduce stock (FIFO)
      ├─ Update Current Stock
      └─ Update Prescription Status:
         └─ Status: Approved → Dispensed
```

### Example 3: Stock Opname Flow

```
1. STAFF GUDANG creates Stock Opname (monthly)
   ├─ Opname Date: 2024-12-31
   └─ Status: Draft

2. STAFF GUDANG counts physical stock
   ├─ Add Items:
   │  ├─ Product: Paracetamol 500mg
   │  ├─ System Qty: 98 (auto from Current Stock)
   │  ├─ Physical Qty: 95 (counted)
   │  └─ Difference: -3 (auto calculate)
   │
   │  ├─ Product: Vitamin C 1000mg
   │  ├─ System Qty: 150
   │  ├─ Physical Qty: 152
   │  └─ Difference: +2
   └─ ...

3. APOTEKER reviews differences
   ├─ Investigate causes
   └─ Approve

4. APOTEKER completes Stock Opname
   ├─ Status: Draft → Completed
   │
   ⚡ AUTO PROCESS:
   ├─ Create Stock Adjustments:
   │  │
   │  ├─ Adjustment 1:
   │  │  ├─ Product: Paracetamol 500mg
   │  │  ├─ Type: Stock Out
   │  │  ├─ Quantity: 3
   │  │  └─ Reason: Opname
   │  │
   │  └─ Adjustment 2:
   │     ├─ Product: Vitamin C 1000mg
   │     ├─ Type: Stock In
   │     ├─ Quantity: 2
   │     └─ Reason: Opname
   │
   ├─ Update Stock Batches:
   │  ├─ Paracetamol: 98 → 95
   │  └─ Vitamin C: 150 → 152
   │
   └─ Update Current Stock:
      └─ Recalculate all totals
```

---

## 🎨 Smart Features Integration

### 1. Auto-Fill & Suggestions

```
When creating Purchase Order Item:
  ✓ Unit Price → Auto from product.net_price
  ✓ Total → Auto calculate (qty × price)

When creating Stock In Item:
  ✓ Batch Number → Auto generate if empty
  ✓ Unit Price → Auto from product.net_price
  ✓ Total → Auto calculate

When creating Sale Item:
  ✓ Unit Price → Auto from product.selling_price
  ✓ Batch → Auto select (FIFO)
  ✓ Total → Auto calculate

When creating Stock Opname Item:
  ✓ System Quantity → Auto from Current Stock
  ✓ Difference → Auto calculate
```

### 2. FIFO (First In First Out)

```python
# Automatic FIFO implementation in Sale
def get_batch_for_sale(product, quantity):
    """
    Get batch using FIFO principle
    Priority: Oldest expired date first
    """
    batches = StockBatch.objects.filter(
        product=product,
        quantity__gte=quantity,
        expired_date__gt=today  # Not expired
    ).order_by('expired_date', 'created_at')
    
    return batches.first()
```

### 3. Stock Alerts

```
Current Stock Status:
  🔴 OUT OF STOCK    → total_quantity = 0
  🟠 LOW STOCK       → total_quantity ≤ minimum_stock
  🔵 OVERSTOCK       → total_quantity ≥ maximum_stock
  🟢 OK              → Normal range

Stock Batch Expiry:
  🔴 EXPIRED         → expired_date < today
  🟠 30 DAYS         → 0 < days_to_expire ≤ 30
  🟡 90 DAYS         → 30 < days_to_expire ≤ 90
  🟢 OK              → days_to_expire > 90
```

### 4. Customer Points System

```python
# Auto calculate points for member customers
def calculate_points(total_amount):
    """
    1 point per Rp 10,000
    """
    return int(total_amount / 10000)

# On Sale Complete:
if customer.customer_type == 'member':
    points = calculate_points(sale.total)
    customer.points += points
    customer.save()

# On Sale Cancel:
if customer.customer_type == 'member':
    points = calculate_points(sale.total)
    customer.points -= points
    customer.save()
```

---

## 🔐 Permission Integration

### Role-Based Access Control

```
┌─────────────────────────────────────────────────────────────┐
│ Module Access Matrix                                        │
├─────────────┬──────┬──────────┬───────┬────────┬───────────┤
│ Module      │Admin │ Apoteker │ Kasir │ Gudang │ Purchasing│
├─────────────┼──────┼──────────┼───────┼────────┼───────────┤
│ Master Data │  ✅  │    ✅    │  View │  View  │   View    │
│ Products    │  ✅  │    ✅    │  View │  View  │   View    │
│ Suppliers   │  ✅  │   View   │   ❌  │   ❌   │    ✅     │
│ PO          │  ✅  │    ✅    │   ❌  │  View  │    ✅     │
│ Stock In    │  ✅  │    ✅    │   ❌  │   ✅   │    ❌     │
│ Stock Batch │  ✅  │    ✅    │  View │   ✅   │   View    │
│ Opname      │  ✅  │    ✅    │   ❌  │   ✅   │    ❌     │
│ Adjustment  │  ✅  │    ✅    │   ❌  │   ✅   │    ❌     │
│ Sales       │  ✅  │    ✅    │   ✅  │   ❌   │    ❌     │
│ Customers   │  ✅  │    ✅    │   ✅  │   ❌   │    ❌     │
│ Prescription│  ✅  │    ✅    │  View │   ❌   │    ❌     │
│ Users       │  ✅  │    ❌    │   ❌  │   ❌   │    ❌     │
└─────────────┴──────┴──────────┴───────┴────────┴───────────┘

Legend:
  ✅ = Full Access (View, Add, Edit, Delete)
  View = View Only
  ❌ = No Access
```

---

## 📊 Audit Trail

### All transactions tracked with:
```
created_at    → When record was created
updated_at    → When record was last updated
created_by    → User who created the record
approved_by   → User who approved (for prescriptions)
```

### Audit Trail Flow:
```
User Login (accounts.User)
    ↓
Create/Update Record
    ↓
Auto-fill created_by/updated_by
    ↓
Track in database
    ↓
Available for reporting & audit
```

---

## 🎯 Best Practices for Integration

### ✅ DO's:

1. **Always complete workflows**
   - Don't leave PO in "Draft" forever
   - Complete Stock In to update inventory
   - Complete Sales to reduce stock

2. **Follow the sequence**
   - Master Data → Inventory → Sales
   - PO → Stock In → Stock Available → Sale

3. **Use auto-features**
   - Let system auto-fill prices
   - Let system auto-generate numbers
   - Let system auto-select batches (FIFO)

4. **Monitor integrations**
   - Check Current Stock after Stock In
   - Verify stock reduced after Sale
   - Review adjustments after Opname

5. **Maintain data integrity**
   - Don't delete records with dependencies
   - Use cancel instead of delete
   - Keep audit trail intact

### ❌ DON'Ts:

1. **Don't bypass workflows**
   - Don't manually edit stock quantities
   - Don't skip approval steps
   - Don't complete without verification

2. **Don't break dependencies**
   - Don't delete products with stock
   - Don't delete batches with sales
   - Don't delete customers with transactions

3. **Don't ignore alerts**
   - Low stock → Order immediately
   - Expired stock → Remove/adjust
   - Out of stock → Stop selling

---

## 🔧 Troubleshooting Integration Issues

### Issue: Stock not updating after Stock In

**Cause**: Stock In status is still "Draft"

**Solution**:
```
1. Open Stock In
2. Click "Complete & Update Stock"
3. Verify Stock Batch created
4. Check Current Stock updated
```

### Issue: Cannot complete Sale (insufficient stock)

**Cause**: Current Stock quantity < Sale quantity

**Solution**:
```
1. Check Current Stock for product
2. If out of stock → Create PO → Stock In
3. If stock exists but not showing:
   - Run: python manage.py update_all_stock
4. Try Sale again
```

### Issue: Wrong batch used in Sale

**Cause**: FIFO not working correctly

**Solution**:
```
1. Check Stock Batches for product
2. Verify expired_date is correct
3. Oldest batch should be used first
4. If wrong batch → Cancel Sale → Retry
```

### Issue: Customer points not updating

**Cause**: Customer type is not "Member"

**Solution**:
```
1. Open Customer record
2. Change customer_type to "Member"
3. Set member_since date
4. Points will update on next sale
```

---

## 📈 Performance Optimization

### Database Queries Optimization:

```python
# Use select_related for ForeignKey
Sale.objects.select_related('customer', 'created_by')

# Use prefetch_related for reverse ForeignKey
Sale.objects.prefetch_related('items__product')

# Use only() to limit fields
Product.objects.only('product_code', 'product_name', 'selling_price')

# Use defer() to exclude fields
Product.objects.defer('product_description', 'indication')
```

### Caching Strategy:

```python
# Cache Current Stock summary
from django.core.cache import cache

def get_current_stock(product_id):
    cache_key = f'current_stock_{product_id}'
    stock = cache.get(cache_key)
    
    if not stock:
        stock = CurrentStock.objects.get(product_id=product_id)
        cache.set(cache_key, stock, 300)  # 5 minutes
    
    return stock
```

---

## 🎓 Summary

### Complete Integration Flow:
```
1. Setup Master Data (Products, Suppliers, etc.)
2. Create Purchase Order (Purchasing)
3. Approve Purchase Order (Apoteker)
4. Receive Goods → Stock In (Gudang)
5. Complete Stock In → Auto Update Stock
6. Monitor Stock Levels (All)
7. Create Sale (Kasir)
8. Complete Sale → Auto Reduce Stock
9. Stock Opname Monthly (Gudang + Apoteker)
10. Complete Opname → Auto Adjust Stock
```

### Key Integration Points:
- ✅ Master Data feeds all modules
- ✅ Inventory tracks all stock movements
- ✅ Sales reduces stock automatically
- ✅ Accounts controls access & audit
- ✅ All modules work together seamlessly

### Success Metrics:
- 📊 Real-time stock accuracy
- 🔄 Automated workflows
- 🎯 FIFO compliance
- 🔐 Complete audit trail
- ⚡ Fast transaction processing

---

**Need Help?**
Refer to WORKFLOW.md for detailed step-by-step processes.
