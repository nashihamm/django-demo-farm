from django.contrib import admin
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
    list_display = ['name', 'description']
    search_fields = ['name']


@admin.register(DrugClass)
class DrugClassAdmin(ImportExportModelAdmin):
    resource_class = DrugClassResource
    list_display = ['name', 'description']
    search_fields = ['name']


@admin.register(NarcoticClass)
class NarcoticClassAdmin(ImportExportModelAdmin):
    resource_class = NarcoticClassResource
    list_display = ['name', 'description']
    search_fields = ['name']


@admin.register(Manufacturer)
class ManufacturerAdmin(ImportExportModelAdmin):
    resource_class = ManufacturerResource
    list_display = ['name', 'phone', 'email']
    search_fields = ['name', 'phone', 'email']


@admin.register(Supplier)
class SupplierAdmin(ImportExportModelAdmin):
    resource_class = SupplierResource
    list_display = ['name', 'contact_person', 'phone', 'email']
    search_fields = ['name', 'contact_person', 'phone']


@admin.register(DosageForm)
class DosageFormAdmin(ImportExportModelAdmin):
    resource_class = DosageFormResource
    list_display = ['name', 'description']
    search_fields = ['name']


@admin.register(StorageLocation)
class StorageLocationAdmin(ImportExportModelAdmin):
    resource_class = StorageLocationResource
    list_display = ['name', 'description']
    search_fields = ['name']


@admin.register(StorageTemperature)
class StorageTemperatureAdmin(ImportExportModelAdmin):
    resource_class = StorageTemperatureResource
    list_display = ['name', 'min_temp', 'max_temp', 'description']
    search_fields = ['name']


@admin.register(Unit)
class UnitAdmin(ImportExportModelAdmin):
    resource_class = UnitResource
    list_display = ['name', 'abbreviation']
    search_fields = ['name', 'abbreviation']


@admin.register(Product)
class ProductAdmin(ImportExportModelAdmin):
    resource_class = ProductResource
    list_display = [
        'product_code', 'product_name', 'category', 'drug_class',
        'selling_price', 'requires_prescription', 'created_at'
    ]
    list_filter = [
        'category', 'drug_class', 'requires_prescription', 'controlled_substance',
        'dosage_form', 'manufacturer', 'supplier'
    ]
    search_fields = [
        'product_code', 'product_name', 'generic_name', 'brand_name',
        'barcode', 'tags'
    ]
    readonly_fields = ['created_at', 'updated_at', 'created_by']
    
    fieldsets = (
        ('Product Identity', {
            'fields': ('product_code', 'product_name', 'generic_name', 'brand_name')
        }),
        ('Classification', {
            'fields': ('drug_class', 'category')
        }),
        ('Supplier & Manufacturer', {
            'fields': ('manufacturer', 'supplier')
        }),
        ('Specification', {
            'fields': ('dosage_form', 'strength_dosage')
        }),
        ('Storage', {
            'fields': ('storage_location', 'storage_temperature')
        }),
        ('Units', {
            'fields': ('purchase_unit', 'sales_unit', 'unit_conversion')
        }),
        ('Pricing', {
            'fields': ('net_price', 'margin_percent', 'selling_price', 'minimum_price', 'maximum_price')
        }),
        ('Stock', {
            'fields': ('minimum_stock', 'maximum_stock', 'reorder_point')
        }),
        ('Regulation', {
            'fields': ('requires_prescription', 'controlled_substance', 'narcotic_class')
        }),
        ('Product Information', {
            'fields': ('product_description', 'indication', 'contraindication', 'side_effects', 'usage_instructions'),
            'classes': ('collapse',)
        }),
        ('Identification', {
            'fields': ('barcode', 'tags')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at', 'created_by'),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)
