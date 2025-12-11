from django.contrib import admin, messages
from django.utils.html import format_html
from import_export import resources, fields
from import_export.admin import ImportExportModelAdmin
from import_export.widgets import ForeignKeyWidget
from .models import (
    Category, DrugClass, NarcoticClass, Manufacturer, Supplier,
    DosageForm, StorageLocation, StorageTemperature, Unit, Product
)


# Resources for Import/Export
class CategoryResource(resources.ModelResource):
    class Meta:
        model = Category
        import_id_fields = ['name']


class DrugClassResource(resources.ModelResource):
    class Meta:
        model = DrugClass
        import_id_fields = ['name']


class NarcoticClassResource(resources.ModelResource):
    class Meta:
        model = NarcoticClass
        import_id_fields = ['name']


class ManufacturerResource(resources.ModelResource):
    class Meta:
        model = Manufacturer
        import_id_fields = ['name']


class SupplierResource(resources.ModelResource):
    class Meta:
        model = Supplier
        import_id_fields = ['name']


class DosageFormResource(resources.ModelResource):
    class Meta:
        model = DosageForm
        import_id_fields = ['name']


class StorageLocationResource(resources.ModelResource):
    class Meta:
        model = StorageLocation
        import_id_fields = ['name']


class StorageTemperatureResource(resources.ModelResource):
    class Meta:
        model = StorageTemperature
        import_id_fields = ['name']


class UnitResource(resources.ModelResource):
    class Meta:
        model = Unit
        import_id_fields = ['name']


class ProductResource(resources.ModelResource):
    drug_class = fields.Field(
        column_name='drug_class',
        attribute='drug_class',
        widget=ForeignKeyWidget(DrugClass, 'name')
    )
    category = fields.Field(
        column_name='category',
        attribute='category',
        widget=ForeignKeyWidget(Category, 'name')
    )
    manufacturer = fields.Field(
        column_name='manufacturer',
        attribute='manufacturer',
        widget=ForeignKeyWidget(Manufacturer, 'name')
    )
    supplier = fields.Field(
        column_name='supplier',
        attribute='supplier',
        widget=ForeignKeyWidget(Supplier, 'name')
    )
    dosage_form = fields.Field(
        column_name='dosage_form',
        attribute='dosage_form',
        widget=ForeignKeyWidget(DosageForm, 'name')
    )
    storage_location = fields.Field(
        column_name='storage_location',
        attribute='storage_location',
        widget=ForeignKeyWidget(StorageLocation, 'name')
    )
    storage_temperature = fields.Field(
        column_name='storage_temperature',
        attribute='storage_temperature',
        widget=ForeignKeyWidget(StorageTemperature, 'name')
    )
    purchase_unit = fields.Field(
        column_name='purchase_unit',
        attribute='purchase_unit',
        widget=ForeignKeyWidget(Unit, 'name')
    )
    sales_unit = fields.Field(
        column_name='sales_unit',
        attribute='sales_unit',
        widget=ForeignKeyWidget(Unit, 'name')
    )
    narcotic_class = fields.Field(
        column_name='narcotic_class',
        attribute='narcotic_class',
        widget=ForeignKeyWidget(NarcoticClass, 'name')
    )
    
    class Meta:
        model = Product
        import_id_fields = ['product_code']
        fields = (
            'product_code', 'product_name', 'generic_name', 'brand_name',
            'drug_class', 'category', 'manufacturer', 'supplier',
            'dosage_form', 'strength_dosage', 'storage_location',
            'storage_temperature', 'purchase_unit', 'sales_unit', 'unit_conversion',
            'net_price', 'margin_percent', 'selling_price', 'minimum_price', 'maximum_price',
            'minimum_stock', 'maximum_stock', 'reorder_point',
            'requires_prescription', 'controlled_substance', 'narcotic_class',
            'product_description', 'indication', 'contraindication', 'side_effects',
            'usage_instructions', 'barcode', 'tags'
        )


# Admin Classes
@admin.register(Category)
class CategoryAdmin(ImportExportModelAdmin):
    resource_class = CategoryResource
    list_display = ['name_badge', 'description', 'product_count']
    search_fields = ['name', 'description']
    warn_unsaved_form = True
    ordering = ['name']
    
    def name_badge(self, obj):
        return format_html(
            '<span style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 6px 14px; border-radius: 16px; font-weight: 500;">{}</span>',
            obj.name
        )
    name_badge.short_description = 'Nama Kategori'
    
    def product_count(self, obj):
        count = obj.product_set.count()
        return format_html('<span style="color: #6b7280; font-weight: 500;">{} produk</span>', count)
    product_count.short_description = 'Jumlah Produk'


@admin.register(DrugClass)
class DrugClassAdmin(ImportExportModelAdmin):
    resource_class = DrugClassResource
    list_display = ['name_badge', 'description', 'product_count']
    warn_unsaved_form = True
    search_fields = ['name', 'description']
    ordering = ['name']
    
    def name_badge(self, obj):
        return format_html(
            '<span style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); color: white; padding: 6px 14px; border-radius: 16px; font-weight: 500;">{}</span>',
            obj.name
        )
    name_badge.short_description = 'Golongan Obat'
    
    def product_count(self, obj):
        count = obj.product_set.count()
        return format_html('<span style="color: #6b7280; font-weight: 500;">{} produk</span>', count)
    product_count.short_description = 'Jumlah Produk'


@admin.register(NarcoticClass)
class NarcoticClassAdmin(ImportExportModelAdmin):
    resource_class = NarcoticClassResource
    list_display = ['name_badge', 'description', 'product_count']
    search_fields = ['name', 'description']
    
    def name_badge(self, obj):
        return format_html(
            '<span style="background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); color: white; padding: 6px 14px; border-radius: 16px; font-weight: 600;">⚠️ {}</span>',
            obj.name
        )
    name_badge.short_description = 'Golongan Narkotika'
    
    def product_count(self, obj):
        count = obj.product_set.count()
        return format_html('<span style="color: #6b7280; font-weight: 500;">{} produk</span>', count)
    product_count.short_description = 'Jumlah Produk'


@admin.register(Manufacturer)
class ManufacturerAdmin(ImportExportModelAdmin):
    resource_class = ManufacturerResource
    list_display = ['name_badge', 'contact_info', 'product_count']
    search_fields = ['name', 'phone', 'email', 'address']
    ordering = ['name']
    list_per_page = 25
    
    fieldsets = (
        ('🏭 Informasi Pabrikan', {
            'fields': ('name',),
            'description': '🔹 Nama perusahaan pabrikan/manufaktur obat.'
        }),
        ('📞 Kontak', {
            'fields': ('phone', 'email', 'address'),
        }),
    )
    
    def name_badge(self, obj):
        return format_html(
            '<span style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); color: white; padding: 6px 14px; border-radius: 16px; font-weight: 500;">🏭 {}</span>',
            obj.name
        )
    name_badge.short_description = 'Nama Pabrikan'
    
    def contact_info(self, obj):
        info = []
        if obj.phone:
            info.append(f'📞 {obj.phone}')
        if obj.email:
            info.append(f'✉️ {obj.email}')
        return format_html('<span style="color: #6b7280; font-size: 12px;">{}</span>', ' | '.join(info) if info else '-')
    contact_info.short_description = 'Kontak'
    
    def product_count(self, obj):
        count = obj.product_set.count()
        return format_html('<span style="color: #6b7280; font-weight: 500;">{} produk</span>', count)
    product_count.short_description = 'Jumlah Produk'


@admin.register(Supplier)
class SupplierAdmin(ImportExportModelAdmin):
    resource_class = SupplierResource
    list_display = ['name_badge', 'contact_person', 'contact_info', 'product_count']
    search_fields = ['name', 'contact_person', 'phone', 'email', 'address']
    ordering = ['name']
    list_per_page = 25
    
    fieldsets = (
        ('🏢 Informasi Supplier', {
            'fields': ('name', 'contact_person'),
            'description': '🔹 Nama perusahaan supplier dan PIC (Person In Charge).'
        }),
        ('📞 Kontak', {
            'fields': ('phone', 'email', 'address'),
        }),
    )
    
    def name_badge(self, obj):
        return format_html(
            '<span style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); color: white; padding: 6px 14px; border-radius: 16px; font-weight: 500;">🏢 {}</span>',
            obj.name
        )
    name_badge.short_description = 'Nama Supplier'
    
    def contact_info(self, obj):
        info = []
        if obj.phone:
            info.append(f'📞 {obj.phone}')
        if obj.email:
            info.append(f'✉️ {obj.email}')
        return format_html('<span style="color: #6b7280; font-size: 12px;">{}</span>', ' | '.join(info) if info else '-')
    contact_info.short_description = 'Kontak'
    
    def product_count(self, obj):
        count = obj.product_set.count()
        return format_html('<span style="color: #6b7280; font-weight: 500;">{} produk</span>', count)
    product_count.short_description = 'Jumlah Produk'


@admin.register(DosageForm)
class DosageFormAdmin(ImportExportModelAdmin):
    resource_class = DosageFormResource
    list_display = ['name_badge', 'description', 'product_count']
    search_fields = ['name', 'description']
    
    def name_badge(self, obj):
        return format_html(
            '<span style="background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); color: #374151; padding: 6px 14px; border-radius: 16px; font-weight: 500;">💊 {}</span>',
            obj.name
        )
    name_badge.short_description = 'Bentuk Sediaan'
    
    def product_count(self, obj):
        count = obj.product_set.count()
        return format_html('<span style="color: #6b7280; font-weight: 500;">{} produk</span>', count)
    product_count.short_description = 'Jumlah Produk'


@admin.register(StorageLocation)
class StorageLocationAdmin(ImportExportModelAdmin):
    resource_class = StorageLocationResource
    list_display = ['name_badge', 'description', 'product_count']
    search_fields = ['name', 'description']
    
    def name_badge(self, obj):
        return format_html(
            '<span style="background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%); color: #374151; padding: 6px 14px; border-radius: 16px; font-weight: 500;">📍 {}</span>',
            obj.name
        )
    name_badge.short_description = 'Lokasi Penyimpanan'
    
    def product_count(self, obj):
        count = obj.product_set.count()
        return format_html('<span style="color: #6b7280; font-weight: 500;">{} produk</span>', count)
    product_count.short_description = 'Jumlah Produk'


@admin.register(StorageTemperature)
class StorageTemperatureAdmin(ImportExportModelAdmin):
    resource_class = StorageTemperatureResource
    list_display = ['name_badge', 'temperature_range', 'description', 'product_count']
    search_fields = ['name', 'description']
    
    fieldsets = (
        ('🌡️ Informasi Suhu', {
            'fields': ('name', ('min_temp', 'max_temp'), 'description'),
            'description': '🔹 Rentang suhu penyimpanan yang diperlukan (dalam Celsius).'
        }),
    )
    
    def name_badge(self, obj):
        return format_html(
            '<span style="background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%); color: #374151; padding: 6px 14px; border-radius: 16px; font-weight: 500;">🌡️ {}</span>',
            obj.name
        )
    name_badge.short_description = 'Nama'
    
    def temperature_range(self, obj):
        if obj.min_temp is not None and obj.max_temp is not None:
            return format_html(
                '<span style="background: #eff6ff; color: #1e40af; padding: 4px 10px; border-radius: 8px; font-weight: 500;">{} - {}°C</span>',
                obj.min_temp, obj.max_temp
            )
        return '-'
    temperature_range.short_description = 'Rentang Suhu'
    
    def product_count(self, obj):
        count = obj.product_set.count()
        return format_html('<span style="color: #6b7280; font-weight: 500;">{} produk</span>', count)
    product_count.short_description = 'Jumlah Produk'


@admin.register(Unit)
class UnitAdmin(ImportExportModelAdmin):
    resource_class = UnitResource
    list_display = ['name_badge', 'abbreviation_badge']
    search_fields = ['name', 'abbreviation']
    
    fieldsets = (
        ('📐 Informasi Satuan', {
            'fields': ('name', 'abbreviation'),
            'description': '🔹 Contoh: Box (BX), Strip (STR), Tablet (TAB), Botol (BTL), dll.'
        }),
    )
    
    def name_badge(self, obj):
        return format_html(
            '<span style="background: linear-gradient(135deg, #d299c2 0%, #fef9d7 100%); color: #374151; padding: 6px 14px; border-radius: 16px; font-weight: 500;">📐 {}</span>',
            obj.name
        )
    name_badge.short_description = 'Nama Satuan'
    
    def abbreviation_badge(self, obj):
        if obj.abbreviation:
            return format_html(
                '<span style="background: #f3f4f6; color: #374151; padding: 4px 10px; border-radius: 8px; font-weight: 600; font-family: monospace;">{}</span>',
                obj.abbreviation
            )
        return '-'
    abbreviation_badge.short_description = 'Singkatan'


@admin.register(Product)
class ProductAdmin(ImportExportModelAdmin):
    resource_class = ProductResource
    
    # Better list display with visual indicators
    list_display = [
        'product_code', 'product_name', 'category_badge', 'drug_class_badge',
        'selling_price_display', 'stock_info', 'prescription_badge', 'created_at'
    ]
    
    list_filter = [
        'category', 'drug_class', 'requires_prescription', 'controlled_substance',
        'dosage_form', 'manufacturer', 'supplier', 'created_at'
    ]
    
    search_fields = [
        'product_code', 'product_name', 'generic_name', 'brand_name',
        'barcode', 'tags'
    ]
    
    readonly_fields = ['created_at', 'updated_at', 'created_by', 'calculated_selling_price']
    
    autocomplete_fields = [
        'drug_class', 'category', 'manufacturer', 'supplier', 
        'dosage_form', 'storage_location', 'storage_temperature',
        'purchase_unit', 'sales_unit', 'narcotic_class'
    ]
    
    # Improved fieldsets with better organization and descriptions
    fieldsets = (
        ('📦 Informasi Dasar Produk', {
            'fields': ('product_code', 'product_name', 'generic_name', 'brand_name'),
            'description': '🔹 Masukkan informasi identitas produk. Kode produk akan otomatis jika dikosongkan.'
        }),
        ('🏷️ Klasifikasi Obat', {
            'fields': ('drug_class', 'category', 'dosage_form', 'strength_dosage'),
            'description': '🔹 Pilih kategori dan bentuk sediaan obat.'
        }),
        ('🏭 Supplier & Pabrikan', {
            'fields': ('manufacturer', 'supplier'),
            'description': '🔹 Pilih pabrikan pembuat dan supplier penyedia produk.'
        }),
        ('📐 Satuan & Konversi', {
            'fields': ('purchase_unit', 'sales_unit', 'unit_conversion'),
            'description': '🔹 Satuan pembelian (dari supplier) dan satuan penjualan (ke customer). Contoh: Beli per Box, Jual per Strip.'
        }),
        ('💰 Harga & Margin', {
            'fields': (
                ('net_price', 'margin_percent'),
                'calculated_selling_price',
                ('selling_price', 'minimum_price', 'maximum_price')
            ),
            'description': '🔹 HNA (Harga Netto Apotek) + Margin = Harga Jual. Sistem akan auto-calculate.'
        }),
        ('📊 Stok Management', {
            'fields': (
                ('minimum_stock', 'maximum_stock'),
                'reorder_point'
            ),
            'description': '🔹 Minimum: Batas stok rendah. Maximum: Batas stok tinggi. Reorder: Kapan harus order ulang.'
        }),
        ('🏪 Penyimpanan', {
            'fields': ('storage_location', 'storage_temperature'),
            'description': '🔹 Lokasi rak dan suhu penyimpanan yang diperlukan.'
        }),
        ('⚕️ Regulasi & Resep', {
            'fields': ('requires_prescription', 'controlled_substance', 'narcotic_class'),
            'description': '🔹 Apakah produk memerlukan resep dokter? Apakah termasuk obat keras/narkotika?'
        }),
        ('📋 Informasi Medis', {
            'fields': ('product_description', 'indication', 'contraindication', 'side_effects', 'usage_instructions'),
            'classes': ('collapse',),
            'description': '🔹 Informasi lengkap untuk apoteker dan customer (opsional).'
        }),
        ('🔍 Identifikasi', {
            'fields': ('barcode', 'tags'),
            'description': '🔹 Barcode untuk scanning dan tags untuk pencarian cepat.'
        }),
        ('📝 Metadata', {
            'fields': ('created_at', 'updated_at', 'created_by'),
            'classes': ('collapse',)
        }),
    )
    
    # Custom display methods for better UX
    def category_badge(self, obj):
        if obj.category:
            return format_html(
                '<span style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 4px 10px; border-radius: 12px; font-size: 11px; font-weight: 500;">{}</span>',
                obj.category.name
            )
        return '-'
    category_badge.short_description = 'Kategori'
    
    def drug_class_badge(self, obj):
        if obj.drug_class:
            return format_html(
                '<span style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); color: white; padding: 4px 10px; border-radius: 12px; font-size: 11px; font-weight: 500;">{}</span>',
                obj.drug_class.name
            )
        return '-'
    drug_class_badge.short_description = 'Golongan'
    
    def selling_price_display(self, obj):
        price_str = f'{obj.selling_price:,.0f}'
        return format_html(
            '<span style="color: #10b981; font-weight: 600; font-size: 13px;">Rp {}</span>',
            price_str
        )
    selling_price_display.short_description = 'Harga Jual'
    
    def stock_info(self, obj):
        # This will show current stock if available
        try:
            from inventory.models import CurrentStock
            stock = CurrentStock.objects.filter(product=obj).first()
            if stock:
                if stock.total_quantity <= 0:
                    return format_html('<span style="color: #ef4444; font-weight: 600;">⚠️ Habis</span>')
                elif stock.total_quantity <= obj.minimum_stock:
                    return format_html('<span style="color: #f59e0b; font-weight: 600;">⚠️ {}</span>', stock.total_quantity)
                else:
                    return format_html('<span style="color: #10b981; font-weight: 500;">✓ {}</span>', stock.total_quantity)
        except:
            pass
        return '-'
    stock_info.short_description = 'Stok'
    
    def prescription_badge(self, obj):
        if obj.requires_prescription:
            return format_html('<span style="background-color: #ef4444; color: white; padding: 3px 8px; border-radius: 8px; font-size: 10px; font-weight: 600;">📋 RESEP</span>')
        return format_html('<span style="color: #6b7280; font-size: 10px;">Bebas</span>')
    prescription_badge.short_description = 'Status'
    
    def calculated_selling_price(self, obj):
        if obj.net_price and obj.margin_percent:
            calc_price = obj.net_price * (1 + obj.margin_percent / 100)
            # Format numbers first to avoid format string conflicts
            calc_price_str = f'{calc_price:,.0f}'
            net_price_str = f'{obj.net_price:,.0f}'
            margin_str = f'{obj.margin_percent}'
            
            return format_html(
                '<div style="background: #f0fdf4; border: 2px solid #10b981; border-radius: 8px; padding: 12px; margin: 8px 0;">'
                '<div style="font-size: 11px; color: #6b7280; margin-bottom: 4px;">💡 Harga Jual Otomatis:</div>'
                '<div style="font-size: 18px; font-weight: 700; color: #10b981;">Rp {}</div>'
                '<div style="font-size: 10px; color: #6b7280; margin-top: 4px;">HNA: Rp {} + Margin {}% = Rp {}</div>'
                '</div>',
                calc_price_str, net_price_str, margin_str, calc_price_str
            )
        return format_html('<div style="color: #9ca3af; font-style: italic;">Isi HNA dan Margin untuk kalkulasi otomatis</div>')
    calculated_selling_price.short_description = 'Kalkulasi Harga'
    
    # Custom list filters for better UX
    list_per_page = 25
    list_max_show_all = 100
    
    # Add actions
    actions = ['duplicate_products', 'mark_as_prescription', 'mark_as_otc']
    
    def duplicate_products(self, request, queryset):
        """Duplicate selected products for quick data entry"""
        count = 0
        for product in queryset:
            product.pk = None
            product.product_code = None  # Will auto-generate
            product.product_name = f"{product.product_name} (Copy)"
            product.save()
            count += 1
        messages.success(request, f'{count} produk berhasil diduplikasi. Jangan lupa edit nama dan kode produk.')
    duplicate_products.short_description = "📋 Duplikasi produk terpilih"
    
    def mark_as_prescription(self, request, queryset):
        """Mark products as requiring prescription"""
        count = queryset.update(requires_prescription=True)
        messages.success(request, f'{count} produk ditandai sebagai obat resep.')
    mark_as_prescription.short_description = "📋 Tandai sebagai obat resep"
    
    def mark_as_otc(self, request, queryset):
        """Mark products as OTC (Over The Counter)"""
        count = queryset.update(requires_prescription=False)
        messages.success(request, f'{count} produk ditandai sebagai obat bebas.')
    mark_as_otc.short_description = "✅ Tandai sebagai obat bebas"
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)
