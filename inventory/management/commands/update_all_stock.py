from django.core.management.base import BaseCommand
from master.models import Product
from inventory.models import CurrentStock


class Command(BaseCommand):
    help = 'Update current stock for all products'

    def handle(self, *args, **options):
        products = Product.objects.all()
        count = 0
        
        self.stdout.write('Updating stock for all products...')
        
        for product in products:
            CurrentStock.update_stock(product)
            count += 1
            if count % 10 == 0:
                self.stdout.write(f'  Processed {count} products...')
        
        self.stdout.write(self.style.SUCCESS(f'✓ Successfully updated stock for {count} products'))
