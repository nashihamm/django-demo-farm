from django.contrib import admin
from django.utils.html import format_html
from django.urls import path
from django.shortcuts import redirect
from django.contrib import messages
from django.db.models import Sum, Count
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import Customer, Sale, SaleItem, Prescription, PrescriptionItem


# Inline classes with better UX
class SaleItemInline(admin.TabularInline):
    model = SaleItem
    extra = 1
    fields = ['product', 'batch', 'quantity', 'unit_price', 'discount', 'total_price', 'notes']
    readonly_fields = ['total_price']
    autocomplete_fields = ['product', 'batch']
    verbose_name = "Item Penjualan"
    verbose_name_plural = "🛒 Daftar Produk yang Dibeli"
    
    classes = ['collapse-open']


class PrescriptionItemInline(admin.TabularInline):
    model = PrescriptionItem
    extra = 1
    fields = ['product', 'quantity', 'dosage_instructions', 'duration_days', 'notes']
    autocomplete_fields = ['product']
    verbose_name = "Item Resep"
    verbose_name_plural = "💊 Daftar Obat dalam Resep"
    
    classes = ['collapse-open']


# Resources
class CustomerResource(resources.ModelResource):
    class Meta:
        model = Customer
        import_id_fields = ['customer_code']


class SaleResource(resources.ModelResource):
    class Meta:
        model = Sale
        import_id_fields = ['sale_number']


# Admin classes
@admin.register(Customer)
class CustomerAdmin(ImportExportModelAdmin):
    resource_class = CustomerResource
    list_display = ['customer_code', 'name', 'customer_type_badge', 'phone', 'points', 'is_active', 'created_at']
    list_filter = ['customer_type', 'is_active', 'created_at']
    search_fields = ['customer_code', 'name', 'phone', 'email', 'insurance_number']
    readonly_fields = ['customer_code', 'created_at', 'updated_at']
    
    fieldsets = (
        ('👤 Informasi Customer', {
            'fields': (('customer_code', 'customer_type'), 'name', ('phone', 'email'), 'address'),
            'description': '🔹 Customer Code otomatis. Pilih tipe: Regular (umum), Member (punya kartu), atau Insurance (pakai asuransi).'
        }),
        ('🏥 Informasi Asuransi', {
            'fields': (('insurance_name', 'insurance_number'),),
            'classes': ('collapse',),
            'description': '🔹 Isi jika customer menggunakan asuransi kesehatan.'
        }),
        ('⭐ Informasi Member', {
            'fields': (('member_since', 'points'),),
            'classes': ('collapse',),
            'description': '🔹 Tanggal bergabung dan poin reward untuk member.'
        }),
        ('📌 Lainnya', {
            'fields': ('notes', 'is_active', ('created_at', 'updated_at')),
            'classes': ('collapse',),
        }),
    )
    
    def customer_type_badge(self, obj):
        colors = {
            'regular': '#6c757d',
            'member': '#ffc107',
            'insurance': '#0d6efd',
        }
        color = colors.get(obj.customer_type, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 3px; font-size: 11px;">{}</span>',
            color, obj.get_customer_type_display()
        )
    customer_type_badge.short_description = 'Type'


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ['sale_number', 'sale_date', 'customer', 'total', 'payment_method', 'status_badge', 'quick_actions', 'created_by']
    list_filter = ['status', 'payment_method', 'has_prescription', 'sale_date', 'created_at']
    search_fields = ['sale_number', 'customer__name', 'prescription_number', 'notes']
    readonly_fields = ['sale_number', 'subtotal', 'total', 'change_amount', 'created_at', 'updated_at', 'created_by']
    inlines = [SaleItemInline]
    date_hierarchy = 'sale_date'
    autocomplete_fields = ['customer']
    
    fieldsets = (
        ('🛒 Informasi Penjualan', {
            'fields': (('sale_number', 'status'), ('sale_date', 'customer')),
            'description': '🔹 Sale Number otomatis. Pilih customer atau biarkan kosong untuk customer umum.'
        }),
        ('💰 Rincian Harga', {
            'fields': (('subtotal', 'discount'), ('tax', 'total')),
            'description': '🔹 Total akan dihitung otomatis dari item-item yang dijual.'
        }),
        ('💳 Pembayaran', {
            'fields': ('payment_method', ('payment_amount', 'change_amount')),
            'description': '🔹 Pilih metode pembayaran. Kembalian akan dihitung otomatis.'
        }),
        ('📋 Resep Dokter', {
            'fields': ('has_prescription', 'prescription_number', 'doctor_name'),
            'classes': ('collapse',),
            'description': '🔹 Centang jika ada resep dokter. Masukkan nomor resep dan nama dokter.'
        }),
        ('📌 Catatan Tambahan', {
            'fields': ('notes', ('created_at', 'updated_at'), 'created_by'),
            'classes': ('collapse',),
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
            actions.append(f'<a href="/admin/sales/sale/{obj.pk}/complete/" style="color: #198754; font-weight: bold;">✓ Complete & Update Stock</a>')
        if obj.status == 'completed':
            actions.append(f'<a href="/admin/sales/sale/{obj.pk}/cancel/" style="color: #dc3545;">✗ Cancel & Restore Stock</a>')
        
        return format_html(' | '.join(actions)) if actions else '-'
    quick_actions.short_description = 'Quick Actions'
    
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('<int:pk>/complete/', self.admin_site.admin_view(self.complete_view), name='sale_complete'),
            path('<int:pk>/cancel/', self.admin_site.admin_view(self.cancel_view), name='sale_cancel'),
        ]
        return custom_urls + urls
    
    def complete_view(self, request, pk):
        sale = Sale.objects.get(pk=pk)
        success, message = sale.complete()
        if success:
            messages.success(request, f'Sale {sale.sale_number} completed. {message}')
        else:
            messages.error(request, f'Cannot complete sale: {message}')
        return redirect('admin:sales_sale_change', pk)
    
    def cancel_view(self, request, pk):
        sale = Sale.objects.get(pk=pk)
        if sale.cancel():
            messages.warning(request, f'Sale {sale.sale_number} cancelled and stock restored.')
        else:
            messages.error(request, f'Cannot cancel sale {sale.sale_number}.')
        return redirect('admin:sales_sale_change', pk)
    
    def action_complete(self, request, queryset):
        count = 0
        errors = []
        for sale in queryset:
            success, message = sale.complete()
            if success:
                count += 1
            else:
                errors.append(f"{sale.sale_number}: {message}")
        
        if count > 0:
            messages.success(request, f'{count} sale(s) completed.')
        if errors:
            messages.error(request, 'Errors: ' + '; '.join(errors))
    action_complete.short_description = "Complete selected sales"
    
    def action_cancel(self, request, queryset):
        count = 0
        for sale in queryset:
            if sale.cancel():
                count += 1
        messages.warning(request, f'{count} sale(s) cancelled.')
    action_cancel.short_description = "Cancel selected sales"
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(SaleItem)
class SaleItemAdmin(admin.ModelAdmin):
    list_display = ['sale', 'product', 'batch', 'quantity', 'unit_price', 'discount', 'total_price']
    list_filter = ['sale__status', 'sale__sale_date']
    search_fields = ['product__product_name', 'sale__sale_number']
    readonly_fields = ['total_price']
    autocomplete_fields = ['product', 'batch']


@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ['prescription_number', 'prescription_date', 'customer', 'doctor_name', 'status_badge', 'quick_actions', 'created_by']
    list_filter = ['status', 'prescription_date', 'created_at']
    search_fields = ['prescription_number', 'customer__name', 'doctor_name', 'doctor_license']
    readonly_fields = ['prescription_number', 'created_at', 'updated_at', 'created_by', 'approved_by']
    inlines = [PrescriptionItemInline]
    date_hierarchy = 'prescription_date'
    autocomplete_fields = ['customer', 'sale']
    
    fieldsets = (
        ('📋 Informasi Resep', {
            'fields': (('prescription_number', 'status'), ('prescription_date', 'customer')),
            'description': '🔹 Prescription Number otomatis. Pilih customer yang membawa resep.'
        }),
        ('👨‍⚕️ Informasi Dokter', {
            'fields': (('doctor_name', 'doctor_license'),),
            'description': '🔹 Nama dokter dan nomor SIP (Surat Izin Praktik) dokter.'
        }),
        ('🏥 Informasi Medis', {
            'fields': ('diagnosis', 'notes'),
            'description': '🔹 Diagnosis penyakit dan catatan medis dari dokter.'
        }),
        ('💊 Penyerahan Obat', {
            'fields': ('sale',),
            'classes': ('collapse',),
            'description': '🔹 Link ke transaksi penjualan saat obat diserahkan ke customer.'
        }),
        ('📝 Audit Trail', {
            'fields': (('created_at', 'updated_at'), ('created_by', 'approved_by')),
            'classes': ('collapse',),
            'description': '🔹 Riwayat pembuatan dan persetujuan resep.'
        }),
    )
    
    actions = ['action_approve', 'action_reject']
    
    def status_badge(self, obj):
        colors = {
            'pending': '#ffc107',
            'approved': '#198754',
            'rejected': '#dc3545',
            'dispensed': '#0d6efd',
        }
        color = colors.get(obj.status, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 5px 12px; border-radius: 4px; font-weight: 500;">{}</span>',
            color, obj.get_status_display()
        )
    status_badge.short_description = 'Status'
    
    def quick_actions(self, obj):
        actions = []
        if obj.status == 'pending':
            actions.append(f'<a href="/admin/sales/prescription/{obj.pk}/approve/" style="color: #198754; font-weight: bold;">✓ Approve</a>')
            actions.append(f'<a href="/admin/sales/prescription/{obj.pk}/reject/" style="color: #dc3545;">✗ Reject</a>')
        
        return format_html(' | '.join(actions)) if actions else '-'
    quick_actions.short_description = 'Quick Actions'
    
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('<int:pk>/approve/', self.admin_site.admin_view(self.approve_view), name='prescription_approve'),
            path('<int:pk>/reject/', self.admin_site.admin_view(self.reject_view), name='prescription_reject'),
        ]
        return custom_urls + urls
    
    def approve_view(self, request, pk):
        prescription = Prescription.objects.get(pk=pk)
        if prescription.approve(request.user):
            messages.success(request, f'Prescription {prescription.prescription_number} approved.')
        else:
            messages.error(request, f'Cannot approve prescription {prescription.prescription_number}.')
        return redirect('admin:sales_prescription_change', pk)
    
    def reject_view(self, request, pk):
        prescription = Prescription.objects.get(pk=pk)
        if prescription.reject():
            messages.warning(request, f'Prescription {prescription.prescription_number} rejected.')
        else:
            messages.error(request, f'Cannot reject prescription {prescription.prescription_number}.')
        return redirect('admin:sales_prescription_change', pk)
    
    def action_approve(self, request, queryset):
        count = 0
        for prescription in queryset:
            if prescription.approve(request.user):
                count += 1
        messages.success(request, f'{count} prescription(s) approved.')
    action_approve.short_description = "Approve selected prescriptions"
    
    def action_reject(self, request, queryset):
        count = 0
        for prescription in queryset:
            if prescription.reject():
                count += 1
        messages.warning(request, f'{count} prescription(s) rejected.')
    action_reject.short_description = "Reject selected prescriptions"
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(PrescriptionItem)
class PrescriptionItemAdmin(admin.ModelAdmin):
    list_display = ['prescription', 'product', 'quantity', 'dosage_instructions', 'duration_days']
    list_filter = ['prescription__status', 'prescription__prescription_date']
    search_fields = ['product__product_name', 'prescription__prescription_number']
    autocomplete_fields = ['product']
