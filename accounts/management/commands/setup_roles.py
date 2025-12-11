from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType


class Command(BaseCommand):
    help = 'Setup user roles and permissions'

    def handle(self, *args, **options):
        self.stdout.write('Setting up roles and permissions...')
        
        # Clear existing groups
        Group.objects.all().delete()
        
        # 1. ADMIN/OWNER - Full access
        admin_group, created = Group.objects.get_or_create(name='Admin')
        # Admin gets all permissions (set via is_superuser)
        self.stdout.write(self.style.SUCCESS('✓ Admin role created'))
        
        # 2. APOTEKER - Manage products, inventory, approve prescriptions
        pharmacist_group, created = Group.objects.get_or_create(name='Apoteker')
        pharmacist_permissions = [
            # Master data
            'view_product', 'add_product', 'change_product',
            'view_category', 'view_drugclass', 'view_manufacturer', 'view_supplier',
            
            # Inventory - full access
            'view_purchaseorder', 'add_purchaseorder', 'change_purchaseorder',
            'view_stockin', 'add_stockin', 'change_stockin',
            'view_stockbatch', 'add_stockbatch', 'change_stockbatch',
            'view_stockopname', 'add_stockopname', 'change_stockopname',
            'view_stockadjustment', 'add_stockadjustment', 'change_stockadjustment',
            'view_currentstock',
            
            # Sales - full access
            'view_sale', 'add_sale', 'change_sale',
            'view_customer', 'add_customer', 'change_customer',
            
            # Prescriptions - full access (approve/reject)
            'view_prescription', 'add_prescription', 'change_prescription',
            'view_prescriptionitem', 'add_prescriptionitem', 'change_prescriptionitem',
        ]
        self._assign_permissions(pharmacist_group, pharmacist_permissions)
        self.stdout.write(self.style.SUCCESS('✓ Apoteker role created'))
        
        # 3. KASIR - Sales transactions, view products
        cashier_group, created = Group.objects.get_or_create(name='Kasir')
        cashier_permissions = [
            # View products
            'view_product', 'view_category', 'view_currentstock',
            
            # Sales
            'view_sale', 'add_sale', 'change_sale',
            'view_saleitem', 'add_saleitem', 'change_saleitem',
            
            # Customers
            'view_customer', 'add_customer', 'change_customer',
            
            # Prescriptions (view only)
            'view_prescription', 'view_prescriptionitem',
        ]
        self._assign_permissions(cashier_group, cashier_permissions)
        self.stdout.write(self.style.SUCCESS('✓ Kasir role created'))
        
        # 4. STAFF GUDANG - Manage stock, receive goods
        warehouse_group, created = Group.objects.get_or_create(name='Staff Gudang')
        warehouse_permissions = [
            # View products
            'view_product', 'view_category',
            
            # Stock management
            'view_stockin', 'add_stockin', 'change_stockin',
            'view_stockbatch', 'add_stockbatch', 'change_stockbatch',
            'view_stockopname', 'add_stockopname', 'change_stockopname',
            'view_stockadjustment', 'add_stockadjustment', 'change_stockadjustment',
            'view_currentstock',
            
            # View PO (cannot create/edit)
            'view_purchaseorder',
        ]
        self._assign_permissions(warehouse_group, warehouse_permissions)
        self.stdout.write(self.style.SUCCESS('✓ Staff Gudang role created'))
        
        # 5. STAFF PURCHASING - Create PO, manage suppliers
        purchasing_group, created = Group.objects.get_or_create(name='Staff Purchasing')
        purchasing_permissions = [
            # View products
            'view_product', 'view_category',
            
            # Suppliers
            'view_supplier', 'add_supplier', 'change_supplier',
            'view_manufacturer',
            
            # Purchase orders
            'view_purchaseorder', 'add_purchaseorder', 'change_purchaseorder',
            
            # View stock
            'view_currentstock', 'view_stockbatch',
        ]
        self._assign_permissions(purchasing_group, purchasing_permissions)
        self.stdout.write(self.style.SUCCESS('✓ Staff Purchasing role created'))
        
        self.stdout.write(self.style.SUCCESS('\n✅ All roles and permissions setup complete!'))
        self.stdout.write('\nRoles created:')
        self.stdout.write('  1. Admin - Full access')
        self.stdout.write('  2. Apoteker - Manage products & inventory')
        self.stdout.write('  3. Kasir - Sales transactions')
        self.stdout.write('  4. Staff Gudang - Stock management')
        self.stdout.write('  5. Staff Purchasing - Purchase orders')
    
    def _assign_permissions(self, group, permission_codenames):
        """Assign permissions to group by codename"""
        for codename in permission_codenames:
            try:
                permission = Permission.objects.get(codename=codename)
                group.permissions.add(permission)
            except Permission.DoesNotExist:
                self.stdout.write(self.style.WARNING(f'  Warning: Permission {codename} not found'))
