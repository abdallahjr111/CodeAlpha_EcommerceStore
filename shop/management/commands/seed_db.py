from django.core.management.base import BaseCommand
from shop.models import Category, Product
from django.utils.text import slugify

class Command(BaseCommand):
    help = 'Seeds the database with example categories and products'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        # Categories
        categories_data = [
            {'name': 'Electronics', 'slug': 'electronics'},
            {'name': 'Clothing', 'slug': 'clothing'},
            {'name': 'Home & Kitchen', 'slug': 'home-kitchen'},
        ]

        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'slug': cat_data['slug']}
            )
            categories[cat_data['name']] = category
            if created:
                self.stdout.write(f'Created category: {category.name}')

        # Products
        products_data = [
            {
                'category': categories['Electronics'],
                'name': 'Modern Smartphone',
                'slug': 'modern-smartphone',
                'description': 'A high-end smartphone with a stunning display and powerful camera.',
                'price': 899.99,
            },
            {
                'category': categories['Electronics'],
                'name': 'Wireless Headphones',
                'slug': 'wireless-headphones',
                'description': 'Noise-canceling headphones with crystal clear sound quality.',
                'price': 199.50,
            },
            {
                'category': categories['Clothing'],
                'name': 'Classic Denim Jacket',
                'slug': 'classic-denim-jacket',
                'description': 'Timeless denim jacket design for a casual yet stylish look.',
                'price': 65.99,
            },
            {
                'category': categories['Clothing'],
                'name': 'Premium Cotton T-shirt',
                'slug': 'premium-cotton-t-shirt',
                'description': 'Soft and breathable 100% cotton t-shirt.',
                'price': 25.00,
            },
            {
                'category': categories['Home & Kitchen'],
                'name': 'Coffee Maker',
                'slug': 'coffee-maker',
                'description': 'Brew your favorite coffee at home with ease.',
                'price': 49.99,
            },
            {
                'category': categories['Home & Kitchen'],
                'name': 'Stainless Steel Cookware Set',
                'slug': 'cookware-set',
                'description': 'Durable and professional-grade cookware for every kitchen.',
                'price': 120.00,
            },
        ]

        for prod_data in products_data:
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                category=prod_data['category'],
                defaults={
                    'slug': prod_data['slug'],
                    'description': prod_data['description'],
                    'price': prod_data['price'],
                    'available': True
                }
            )
            if created:
                self.stdout.write(f'Created product: {product.name}')

        self.stdout.write(self.style.SUCCESS('Successfully seeded the database!'))
