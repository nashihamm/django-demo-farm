from django.contrib import admin
from django.utils.html import format_html
from django.urls import path
from django.shortcuts import redirect
from django.contrib import messages
from django.db import models
from django.db.models import Sum, Count, Q, F
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import (
    PurchaseOrder, PurchaseOrderItem, StockIn, StockInItem,
    StockBatch, StockOpname, StockOpnameItem, StockAdjustment, CurrentStock
)


# Inline classes with better UX
class PurchaseOrderItemInline(admin.TabularInline):
    model = PurchaseOrderItem
    extra = 1
    fields = ['product', 'quantity', 'unit_price', 'total_price', 'received_quantity', 'notes']
    readonly_fields = ['total_price']
    autocomplete_fields = ['product']
    verbose_name = "Item Pesanan"
    verbose_name_plural = "📦 Daftar Item yang Dipesan"
    
    classes = ['collapse-open']  # Keep it open by default
    
    def get_formset(self, request, obj=None, **kwargs):
        formset = super().get_formset(request, obj, **kwargs)
        # Auto-fill unit_price from product
        return formset


class StockInItemInline(admin.TabularInline):
    model = StockInItem
    extra = 1
    fields = ['product', 'batch_number', 'expired_date', 'quantity', 'unit_price', 'total_price', 'notes']
    readonly_fields = ['total_price']
    autocomplete_fields = ['product']
    verbose_name = "Item Barang Masuk"
    verbose_name_plural = "📦 Daftar Barang yang Diterima"
    
    classes = ['collapse-open']


class StockOpnameItemInline(admin.TabularInline):
    model = StockOpnameItem
    extra = 1
    fields = ['product', 'batch', 'system_quantity', 'physical_quantity', 'difference', 'notes']
    readonly_fields = ['difference']
    autocomplete_fields = ['product', 'batch']
    verbose_name = "Item Stock Opname"
    verbose_name_plural = "📋 Daftar Item yang Dihitung"
    
    classes = ['collapse-open']


# Resources for Import/Export
class PurchaseOrderResource(resources.ModelResource):
    class Meta:
        model = PurchaseOrder
        import_id_fields = ['po_number']


class StockInResource(resources.ModelResource):
    class Meta:
        model = StockIn
        import_id_fields = ['receipt_number']


class StockBatchResource(resources.ModelResource):
    class Meta:
        model = StockBatch
        fields = ('product__product_code', 'product__product_name', 'batch_number', 
                  'expired_date', 'quantity', 'unit_price', 'created_at')


class StockAdjustmentResource(resources.ModelResource):
    class Meta:
        model = StockAdjustment
        import_id_fields = ['adjustment_number']


# Admin classes
@admin.register(PurchaseOrder)
class PurchaseOrderAdmin(admin.ModelAdmin):
    list_display = ['po_number', 'supplier', 'po_date', 'expected_date', 'status_badge', 'total', 'quick_actions', 'created_by']
    list_filter = ['status', 'po_date', 'supplier', 'created_at']
    search_fields = ['po_number', 'supplier__name', 'notes']
    readonly_fields = ['po_number', 'subtotal', 'total', 'created_at', 'updated_at', 'created_by']
    inlines = [PurchaseOrderItemInline]
    date_hierarchy = 'po_date'
    
    fieldsets = (
        ('📝 Informasi Purchase Order', {
            'fields': (('po_number', 'status'), 'supplier', ('po_date', 'expected_date')),
            'description': '🔹 PO Number akan otomatis dibuat. Pilih supplier dan tanggal pengiriman yang diharapkan.'
        }),
        ('💰 Informasi Keuangan', {
            'fields': (('subtotal', 'discount'), ('tax', 'total')),
            'description': '🔹 Total akan dihitung otomatis dari item-item yang diinput di bawah.'
        }),
        ('📌 Catatan Tambahan', {
            'fields': ('notes', ('created_at', 'updated_at'), 'created_by'),
            'classes': ('collapse',),
            'description': '🔹 Catatan internal untuk PO ini.'
        }),
    )
    
    actions = ['action_submit', 'action_approve', 'action_cancel']
    
    def status_badge(self, obj):
        colors = {
            'draft': '#6c757d',
            'submitted': '#0d6efd',
            'approved': '#198754',
            'received': '#0d9488',
            'cancelled': '#dc3545',
        }
        color = colors.get(obj.status, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 5px 12px; border-radius: 4px; font-weight: 500;">{}</span>',
            color, obj.get_status_display()
        )
    status_badge.short_description = 'Status'
    
    def quick_actions(self, obj):
        actions = []
        if obj.status == 'draft':
            actions.append(f'<a href="/admin/inventory/purchaseorder/{obj.pk}/submit/" style="color: #0d6efd;">✓ Submit</a>')
        if obj.status == 'submitted':
            actions.append(f'<a href="/admin/inventory/purchaseorder/{obj.pk}/approve/" style="color: #198754;">✓ Approve</a>')
        if obj.status in ['draft', 'submitted']:
            actions.append(f'<a href="/admin/inventory/purchaseorder/{obj.pk}/cancel/" style="color: #dc3545;">✗ Cancel</a>')
        
        return format_html(' | '.join(actions)) if actions else '-'
    quick_actions.short_description = 'Quick Actions'
    
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('<int:pk>/submit/', self.admin_site.admin_view(self.submit_view), name='po_submit'),
            path('<int:pk>/approve/', self.admin_site.admin_view(self.approve_view), name='po_approve'),
            path('<int:pk>/cancel/', self.admin_site.admin_view(self.cancel_view), name='po_cancel'),
        ]
        return custom_urls + urls
    
    def submit_view(self, request, pk):
        po = PurchaseOrder.objects.get(pk=pk)
        if po.submit():
            messages.success(request, f'PO {po.po_number} has been submitted.')
        else:
            messages.error(request, f'Cannot submit PO {po.po_number}.')
        return redirect('admin:inventory_purchaseorder_change', pk)
    
    def approve_view(self, request, pk):
        po = PurchaseOrder.objects.get(pk=pk)
        if po.approve():
            messages.success(request, f'PO {po.po_number} has been approved.')
        else:
            messages.error(request, f'Cannot approve PO {po.po_number}.')
        return redirect('admin:inventory_purchaseorder_change', pk)
    
    def cancel_view(self, request, pk):
        po = PurchaseOrder.objects.get(pk=pk)
        if po.cancel():
            messages.warning(request, f'PO {po.po_number} has been cancelled.')
        else:
            messages.error(request, f'Cannot cancel PO {po.po_number}.')
        return redirect('admin:inventory_purchaseorder_change', pk)
    
    def action_submit(self, request, queryset):
        count = 0
        for po in queryset:
            if po.submit():
                count += 1
        messages.success(request, f'{count} PO(s) submitted.')
    action_submit.short_description = "Submit selected POs"
    
    def action_approve(self, request, queryset):
        count = 0
        for po in queryset:
            if po.approve():
                count += 1
        messages.success(request, f'{count} PO(s) approved.')
    action_approve.short_description = "Approve selected POs"
    
    def action_cancel(self, request, queryset):
        count = 0
        for po in queryset:
            if po.cancel():
                count += 1
        messages.warning(request, f'{count} PO(s) cancelled.')
    action_cancel.short_description = "Cancel selected POs"
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(PurchaseOrderItem)
class PurchaseOrderItemAdmin(admin.ModelAdmin):
    list_display = ['purchase_order', 'product', 'quantity', 'unit_price', 'total_price', 'received_quantity']
    list_filter = ['purchase_order__status', 'purchase_order__po_date']
    search_fields = ['product__product_name', 'purchase_order__po_number']
    readonly_fields = ['total_price']


@admin.register(StockIn)
class StockInAdmin(admin.ModelAdmin):
    list_display = ['receipt_number', 'supplier', 'receipt_date', 'invoice_number', 'status_badge', 'total_amount', 'quick_actions', 'created_by']
    list_filter = ['status', 'receipt_date', 'supplier', 'created_at']
    search_fields = ['receipt_number', 'invoice_number', 'supplier__name', 'notes']
    readonly_fields = ['receipt_number', 'total_amount', 'created_at', 'updated_at', 'created_by']
    inlines = [StockInItemInline]
    date_hierarchy = 'receipt_date'
    
    fieldsets = (
        ('📦 Informasi Penerimaan Barang', {
            'fields': (('receipt_number', 'status'), 'purchase_order', 'supplier', ('receipt_date', 'invoice_number')),
            'description': '🔹 Receipt Number otomatis. Hubungkan dengan PO jika ada. Masukkan nomor invoice dari supplier.'
        }),
        ('💰 Total Nilai Barang', {
            'fields': ('total_amount',),
            'description': '🔹 Total akan dihitung otomatis dari item-item yang diterima.'
        }),
        ('📌 Catatan Tambahan', {
            'fields': ('notes', ('created_at', 'updated_at'), 'created_by'),
            'classes': ('collapse',),
            'description': '🔹 Catatan kondisi barang, kekurangan, atau informasi penting lainnya.'
        }),
    )
    
    actions = ['action_complete', 'action_cancel']
    
    def status_badge(self, obj):
        colors = {
            'draft': '#6c757d',
            'completed': '#198754',
            'cancelled': '#dc3545',
        }
        color = colors.get(obj.status, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 5px 12px; border-radius: 4px; font-weight: 500;">{}</span>',
            color, obj.get_status_display()
        )
    status_badge.short_description = 'Status'
    
    def quick_actions(self, obj):
        actions = []
        if obj.status == 'draft':
            actions.append(f'<a href="/admin/inventory/stockin/{obj.pk}/complete/" style="color: #198754; font-weight: bold;">✓ Complete & Update Stock</a>')
            actions.append(f'<a href="/admin/inventory/stockin/{obj.pk}/cancel/" style="color: #dc3545;">✗ Cancel</a>')
        
        return format_html(' | '.join(actions)) if actions else '-'
    quick_actions.short_description = 'Quick Actions'
    
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('<int:pk>/complete/', self.admin_site.admin_view(self.complete_view), name='stockin_complete'),
            path('<int:pk>/cancel/', self.admin_site.admin_view(self.cancel_view), name='stockin_cancel'),
        ]
        return custom_urls + urls
    
    def complete_view(self, request, pk):
        stockin = StockIn.objects.get(pk=pk)
        if stockin.complete():
            messages.success(request, f'Stock In {stockin.receipt_number} completed. Inventory updated.')
        else:
            messages.error(request, f'Cannot complete Stock In {stockin.receipt_number}.')
        return redirect('admin:inventory_stockin_change', pk)
    
    def cancel_view(self, request, pk):
        stockin = StockIn.objects.get(pk=pk)
        if stockin.cancel():
            messages.warning(request, f'Stock In {stockin.receipt_number} cancelled.')
        else:
            messages.error(request, f'Cannot cancel Stock In {stockin.receipt_number}.')
        return redirect('admin:inventory_stockin_change', pk)
    
    def action_complete(self, request, queryset):
        count = 0
        for stockin in queryset:
            if stockin.complete():
                count += 1
        messages.success(request, f'{count} Stock In(s) completed and inventory updated.')
    action_complete.short_description = "Complete selected Stock Ins"
    
    def action_cancel(self, request, queryset):
        count = 0
        for stockin in queryset:
            if stockin.cancel():
                count += 1
        messages.warning(request, f'{count} Stock In(s) cancelled.')
    action_cancel.short_description = "Cancel selected Stock Ins"
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(StockInItem)
class StockInItemAdmin(admin.ModelAdmin):
    list_display = ['stock_in', 'product', 'batch_number', 'expired_date', 'quantity', 'unit_price', 'total_price']
    list_filter = ['stock_in__status', 'expired_date', 'stock_in__receipt_date']
    search_fields = ['product__product_name', 'batch_number', 'stock_in__receipt_number']
    readonly_fields = ['total_price']


@admin.register(StockBatch)
class StockBatchAdmin(ImportExportModelAdmin):
    resource_class = StockBatchResource
    list_display = ['product', 'batch_number', 'expired_date', 'quantity', 'unit_price', 'expiry_status', 'created_at']
    list_filter = ['expired_date', 'created_at']
    search_fields = ['product__product_name', 'product__product_code', 'batch_number']
    readonly_fields = ['stock_in_item', 'created_at', 'updated_at']
    date_hierarchy = 'expired_date'
    
    def expiry_status(self, obj):
        if obj.is_expired:
            return format_html('<span style="background-color: #dc3545; color: white; padding: 5px 10px; border-radius: 4px; font-weight: bold;">⚠ EXPIRED</span>')
        elif obj.days_to_expire <= 30:
            return format_html('<span style="background-color: #fd7e14; color: white; padding: 5px 10px; border-radius: 4px; font-weight: bold;">⚠ {} days</span>', obj.days_to_expire)
        elif obj.days_to_expire <= 90:
            return format_html('<span style="background-color: #ffc107; color: black; padding: 5px 10px; border-radius: 4px;">⏰ {} days</span>', obj.days_to_expire)
        else:
            return format_html('<span style="color: #198754; font-weight: 500;">✓ {} days</span>', obj.days_to_expire)
    expiry_status.short_description = 'Expiry Status'
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        # Show only batches with quantity > 0 by default
        if not request.GET.get('quantity__exact'):
            qs = qs.filter(quantity__gt=0)
        return qs


@admin.register(StockOpname)
class StockOpnameAdmin(admin.ModelAdmin):
    list_display = ['opname_number', 'opname_date', 'status_badge', 'item_count', 'total_difference', 'quick_actions', 'created_by']
    list_filter = ['status', 'opname_date', 'created_at']
    search_fields = ['opname_number', 'notes']
    readonly_fields = ['opname_number', 'created_at', 'updated_at', 'created_by']
    inlines = [StockOpnameItemInline]
    date_hierarchy = 'opname_date'
    
    fieldsets = (
        ('📋 Informasi Stock Opname', {
            'fields': (('opname_number', 'status'), 'opname_date'),
            'description': '🔹 Stock Opname adalah proses penghitungan fisik stok untuk mencocokkan dengan sistem. Opname Number otomatis.'
        }),
        ('📌 Catatan Tambahan', {
            'fields': ('notes', ('created_at', 'updated_at'), 'created_by'),
            'classes': ('collapse',),
            'description': '🔹 Catatan hasil opname, temuan, atau informasi penting.'
        }),
    )
    
    actions = ['action_complete']
    
    def status_badge(self, obj):
        colors = {
            'draft': '#6c757d',
            'completed': '#198754',
            'cancelled': '#dc3545',
        }
        color = colors.get(obj.status, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 5px 12px; border-radius: 4px; font-weight: 500;">{}</span>',
            color, obj.get_status_display()
        )
    status_badge.short_description = 'Status'
    
    def item_count(self, obj):
        return obj.items.count()
    item_count.short_description = 'Items'
    
    def total_difference(self, obj):
        total = sum(item.difference for item in obj.items.all())
        if total > 0:
            return format_html('<span style="color: #198754; font-weight: bold;">+{}</span>', total)
        elif total < 0:
            return format_html('<span style="color: #dc3545; font-weight: bold;">{}</span>', total)
        return '0'
    total_difference.short_description = 'Total Diff'
    
    def quick_actions(self, obj):
        if obj.status == 'draft':
            return format_html(
                '<a href="/admin/inventory/stockopname/{}/complete/" style="color: #198754; font-weight: bold;">✓ Complete & Create Adjustments</a>',
                obj.pk
            )
        return '-'
    quick_actions.short_description = 'Quick Actions'
    
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('<int:pk>/complete/', self.admin_site.admin_view(self.complete_view), name='opname_complete'),
        ]
        return custom_urls + urls
    
    def complete_view(self, request, pk):
        opname = StockOpname.objects.get(pk=pk)
        if opname.complete():
            messages.success(request, f'Stock Opname {opname.opname_number} completed. Adjustments created.')
        else:
            messages.error(request, f'Cannot complete Stock Opname {opname.opname_number}.')
        return redirect('admin:inventory_stockopname_change', pk)
    
    def action_complete(self, request, queryset):
        count = 0
        for opname in queryset:
            if opname.complete():
                count += 1
        messages.success(request, f'{count} Stock Opname(s) completed.')
    action_complete.short_description = "Complete selected Stock Opnames"
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(StockOpnameItem)
class StockOpnameItemAdmin(admin.ModelAdmin):
    list_display = ['stock_opname', 'product', 'batch', 'system_quantity', 'physical_quantity', 'difference_badge']
    list_filter = ['stock_opname__status', 'stock_opname__opname_date']
    search_fields = ['product__product_name', 'stock_opname__opname_number']
    readonly_fields = ['difference']
    
    def difference_badge(self, obj):
        if obj.difference > 0:
            return format_html('<span style="color: #198754; font-weight: bold; font-size: 14px;">+{}</span>', obj.difference)
        elif obj.difference < 0:
            return format_html('<span style="color: #dc3545; font-weight: bold; font-size: 14px;">{}</span>', obj.difference)
        else:
            return format_html('<span style="color: #6c757d;">0</span>')
    difference_badge.short_description = 'Difference'


@admin.register(StockAdjustment)
class StockAdjustmentAdmin(ImportExportModelAdmin):
    resource_class = StockAdjustmentResource
    list_display = ['adjustment_number', 'adjustment_date', 'product', 'adjustment_type_badge', 'reason_badge', 'quantity', 'created_by']
    list_filter = ['adjustment_type', 'reason', 'adjustment_date', 'created_at']
    search_fields = ['adjustment_number', 'product__product_name', 'product__product_code', 'notes']
    readonly_fields = ['adjustment_number', 'created_at', 'created_by']
    date_hierarchy = 'adjustment_date'
    
    fieldsets = (
        ('📝 Informasi Penyesuaian Stok', {
            'fields': (('adjustment_number', 'adjustment_date'), ('adjustment_type', 'reason')),
            'description': '🔹 Adjustment Number otomatis. Pilih tipe (Masuk/Keluar) dan alasan penyesuaian.'
        }),
        ('📦 Detail Produk', {
            'fields': ('product', 'batch', 'quantity'),
            'description': '🔹 Pilih produk, batch, dan jumlah yang disesuaikan. Untuk tipe "Keluar", quantity akan mengurangi stok.'
        }),
        ('📌 Catatan Tambahan', {
            'fields': ('notes', 'created_at', 'created_by'),
            'classes': ('collapse',),
            'description': '🔹 Jelaskan detail penyesuaian untuk audit trail.'
        }),
    )
    
    def adjustment_type_badge(self, obj):
        color = '#198754' if obj.adjustment_type == 'in' else '#dc3545'
        icon = '↑' if obj.adjustment_type == 'in' else '↓'
        return format_html(
            '<span style="background-color: {}; color: white; padding: 5px 12px; border-radius: 4px; font-weight: 500;">{} {}</span>',
            color, icon, obj.get_adjustment_type_display()
        )
    adjustment_type_badge.short_description = 'Type'
    
    def reason_badge(self, obj):
        colors = {
            'damaged': '#dc3545',
            'expired': '#fd7e14',
            'lost': '#6c757d',
            'found': '#198754',
            'return': '#0d6efd',
            'opname': '#6610f2',
            'other': '#6c757d',
        }
        color = colors.get(obj.reason, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px; font-size: 12px;">{}</span>',
            color, obj.get_reason_display()
        )
    reason_badge.short_description = 'Reason'
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(CurrentStock)
class CurrentStockAdmin(admin.ModelAdmin):
    list_display = ['product', 'total_quantity', 'total_batches', 'expired_quantity', 'near_expiry_quantity', 'stock_status', 'last_updated']
    list_filter = ['last_updated']
    search_fields = ['product__product_name', 'product__product_code']
    readonly_fields = ['product', 'total_quantity', 'total_batches', 'expired_quantity', 'near_expiry_quantity', 'last_updated']
    
    actions = ['action_refresh_stock']
    
    def has_add_permission(self, request):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False
    
    def stock_status(self, obj):
        if obj.total_quantity <= 0:
            return format_html('<span style="background-color: #dc3545; color: white; padding: 5px 10px; border-radius: 4px; font-weight: bold;">⚠ OUT OF STOCK</span>')
        elif obj.total_quantity <= obj.product.minimum_stock:
            return format_html('<span style="background-color: #fd7e14; color: white; padding: 5px 10px; border-radius: 4px; font-weight: bold;">⚠ LOW STOCK</span>')
        elif obj.total_quantity >= obj.product.maximum_stock:
            return format_html('<span style="background-color: #0d6efd; color: white; padding: 5px 10px; border-radius: 4px;">📦 OVERSTOCK</span>')
        else:
            return format_html('<span style="color: #198754; font-weight: 500;">✓ OK</span>')
    stock_status.short_description = 'Status'
    
    def action_refresh_stock(self, request, queryset):
        count = 0
        for stock in queryset:
            CurrentStock.update_stock(stock.product)
            count += 1
        messages.success(request, f'{count} stock(s) refreshed.')
    action_refresh_stock.short_description = "Refresh selected stocks"
    
    def changelist_view(self, request, extra_context=None):
        # Add summary statistics
        extra_context = extra_context or {}
        
        total_products = CurrentStock.objects.count()
        out_of_stock = CurrentStock.objects.filter(total_quantity=0).count()
        low_stock = CurrentStock.objects.filter(
            total_quantity__gt=0,
            total_quantity__lte=F('product__minimum_stock')
        ).count()
        
        extra_context['summary'] = {
            'total_products': total_products,
            'out_of_stock': out_of_stock,
            'low_stock': low_stock,
        }
        
        return super().changelist_view(request, extra_context)
