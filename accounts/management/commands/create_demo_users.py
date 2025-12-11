from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group
from accounts.models import UserProfile


class Command(BaseCommand):
    help = 'Create demo users for each role'

    def handle(self, *args, **options):
        self.stdout.write('Creating demo users...')
        
        demo_users = [
            {
                'username': 'admin',
                'password': 'admin123',
                'email': 'admin@apotek.com',
                'first_name': 'Admin',
                'last_name': 'Apotek',
                'is_staff': True,
                'is_superuser': True,
                'role': 'admin',
                'employee_id': 'EMP001',
            },
            {
                'username': 'apoteker',
                'password': 'apoteker123',
                'email': 'apoteker@apotek.com',
                'first_name': 'Dr. Budi',
                'last_name': 'Santoso',
                'is_staff': True,
                'role': 'pharmacist',
                'employee_id': 'EMP002',
                'group': 'Apoteker',
            },
            {
                'username': 'kasir',
                'password': 'kasir123',
                'email': 'kasir@apotek.com',
                'first_name': 'Siti',
                'last_name': 'Nurhaliza',
                'is_staff': True,
                'role': 'cashier',
                'employee_id': 'EMP003',
                'group': 'Kasir',
            },
            {
                'username': 'gudang',
                'password': 'gudang123',
                'email': 'gudang@apotek.com',
                'first_name': 'Ahmad',
                'last_name': 'Yani',
                'is_staff': True,
                'role': 'warehouse',
                'employee_id': 'EMP004',
                'group': 'Staff Gudang',
            },
            {
                'username': 'purchasing',
                'password': 'purchasing123',
                'email': 'purchasing@apotek.com',
                'first_name': 'Dewi',
                'last_name': 'Lestari',
                'is_staff': True,
                'role': 'purchasing',
                'employee_id': 'EMP005',
                'group': 'Staff Purchasing',
            },
        ]
        
        for user_data in demo_users:
            username = user_data['username']
            
            # Check if user exists
            if User.objects.filter(username=username).exists():
                self.stdout.write(self.style.WARNING(f'  User {username} already exists, skipping...'))
                continue
            
            # Create user
            user = User.objects.create_user(
                username=user_data['username'],
                password=user_data['password'],
                email=user_data['email'],
                first_name=user_data['first_name'],
                last_name=user_data['last_name'],
                is_staff=user_data.get('is_staff', False),
                is_superuser=user_data.get('is_superuser', False),
            )
            
            # Update profile
            profile = user.profile
            profile.role = user_data['role']
            profile.employee_id = user_data['employee_id']
            profile.save()
            
            # Add to group
            if 'group' in user_data:
                try:
                    group = Group.objects.get(name=user_data['group'])
                    user.groups.add(group)
                except Group.DoesNotExist:
                    self.stdout.write(self.style.WARNING(f'  Group {user_data["group"]} not found'))
            
            self.stdout.write(self.style.SUCCESS(f'✓ Created user: {username} ({user_data["role"]})'))
        
        self.stdout.write(self.style.SUCCESS('\n✅ Demo users created!'))
        self.stdout.write('\nLogin credentials:')
        self.stdout.write('  admin / admin123 - Admin/Owner')
        self.stdout.write('  apoteker / apoteker123 - Apoteker')
        self.stdout.write('  kasir / kasir123 - Kasir')
        self.stdout.write('  gudang / gudang123 - Staff Gudang')
        self.stdout.write('  purchasing / purchasing123 - Staff Purchasing')
