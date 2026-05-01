import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from store.models import Category, Product

# Create Category
cat, _ = Category.objects.get_or_create(name='Laptops')

laptops_data = [
    # Apple
    ("Apple MacBook Air M2", "Ultra-thin and light laptop with the powerful M2 chip.", 1199.00),
    ("Apple MacBook Pro 14", "Professional-grade performance with the M2 Pro chip.", 1999.00),
    ("Apple MacBook Pro 16", "The ultimate pro laptop with maxed-out performance.", 2499.00),
    
    # Dell
    ("Dell XPS 13", "Premium compact laptop with an infinity-edge display.", 999.00),
    ("Dell XPS 15", "Powerful creator laptop with a stunning 4K OLED screen.", 1799.00),
    ("Dell Alienware m15 R7", "High-performance gaming laptop with advanced cooling.", 1499.00),
    ("Dell Inspiron 15", "Everyday laptop for work and entertainment.", 599.00),
    
    # HP
    ("HP Spectre x360", "Luxurious 2-in-1 convertible with a gem-cut design.", 1299.00),
    ("HP Envy 14", "Sleek and powerful laptop for creators on the go.", 1099.00),
    ("HP OMEN 16", "Desktop-caliber gaming in a portable form factor.", 1399.00),
    ("HP Pavilion Aero", "Ultra-lightweight laptop for everyday tasks.", 749.00),
    
    # Lenovo
    ("Lenovo ThinkPad X1 Carbon", "The gold standard for business laptops, ultra-light and durable.", 1599.00),
    ("Lenovo Yoga 9i", "Premium 2-in-1 with a rotating soundbar and beautiful display.", 1399.00),
    ("Lenovo Legion 5 Pro", "Top-tier gaming performance with an excellent QHD screen.", 1499.00),
    ("Lenovo IdeaPad Slim 5", "Affordable and slim laptop for students.", 649.00),
    
    # Asus
    ("Asus ROG Zephyrus G14", "Powerful and compact gaming laptop with the AniMe Matrix.", 1499.00),
    ("Asus ZenBook 14 OLED", "Elegant thin-and-light with an incredible OLED screen.", 1099.00),
    ("Asus VivoBook Pro", "Affordable creator laptop with strong performance.", 899.00),
    ("Asus TUF Dash F15", "Durable and affordable gaming laptop.", 999.00),
    
    # Acer
    ("Acer Swift 3", "Excellent value thin-and-light laptop.", 699.00),
    ("Acer Predator Helios 300", "Popular gaming laptop with great price-to-performance.", 1299.00),
    ("Acer Aspire 5", "Budget-friendly everyday laptop.", 499.00),
    ("Acer Nitro 5", "Entry-level gaming laptop.", 799.00),
    
    # MSI
    ("MSI Stealth GS66", "Ultra-thin gaming laptop with premium build.", 1899.00),
    ("MSI Raider GE76", "Extreme gaming performance with RGB light bar.", 2299.00),
    ("MSI Katana GF66", "Accessible gaming laptop with a sharp design.", 999.00)
]

for name, desc, price in laptops_data:
    Product.objects.get_or_create(
        name=name,
        defaults={
            'description': desc,
            'price': price,
            'stock': 50,
            'category': cat,
        }
    )

print(f"Successfully added {len(laptops_data)} laptops across various companies and series!")
