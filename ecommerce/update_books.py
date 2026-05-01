import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from store.models import Category, Product

cat, _ = Category.objects.get_or_create(name='Books')

# Update existing books
book = Product.objects.filter(name='The Great Gatsby').first()
if book:
    book.image = 'products/great_gatsby.png'
    book.save()

book = Product.objects.filter(name='1984').first()
if book:
    book.image = 'products/1984.png'
    book.save()

book = Product.objects.filter(name='To Kill a Mockingbird').first()
if book:
    book.image = 'products/mockingbird.png'
    book.save()

book = Product.objects.filter(name='The Catcher in the Rye').first()
if book:
    book.image = 'products/catcher.png'
    book.save()

# Add new books
Product.objects.get_or_create(
    name='Moby Dick',
    defaults={
        'description': 'The epic tale of the white whale by Herman Melville.',
        'price': 14.50,
        'stock': 40,
        'category': cat,
        'image': 'products/moby_dick.png'
    }
)

Product.objects.get_or_create(
    name='Pride and Prejudice',
    defaults={
        'description': 'A romantic novel of manners by Jane Austen.',
        'price': 11.20,
        'stock': 60,
        'category': cat,
        'image': 'products/pride.png'
    }
)

print('Books updated and new ones added successfully!')
