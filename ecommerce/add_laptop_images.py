import os
import django
import urllib.request
from django.core.files.base import ContentFile

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from store.models import Category, Product

# Detailed image URLs for specific laptop models and series
model_images = {
    "MacBook Air": "https://images.unsplash.com/photo-1611186871348-b1ce696e52c9?w=800&q=80",
    "MacBook Pro": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=800&q=80",
    "XPS": "https://images.unsplash.com/photo-1593642632823-8f785ba67e45?w=800&q=80",
    "Alienware": "https://images.unsplash.com/photo-1587202372634-32705e3bf49c?w=800&q=80",
    "Inspiron": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=800&q=80",
    "Spectre": "https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=800&q=80",
    "Envy": "https://images.unsplash.com/photo-1629131726692-1accd0c53ce0?w=800&q=80",
    "OMEN": "https://images.unsplash.com/photo-1600861194942-f883de0dfe96?w=800&q=80",
    "Pavilion": "https://images.unsplash.com/photo-1544731612-de7f96afe55f?w=800&q=80",
    "ThinkPad": "https://images.unsplash.com/photo-1585792180666-f7347c490ee2?w=800&q=80",
    "Yoga": "https://images.unsplash.com/photo-1531297484001-80022131f5a1?w=800&q=80",
    "Legion": "https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2?w=800&q=80",
    "IdeaPad": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=800&q=80",
    "ROG": "https://images.unsplash.com/photo-1593640408182-31c70c8268f5?w=800&q=80",
    "ZenBook": "https://images.unsplash.com/photo-1629131726692-1accd0c53ce0?w=800&q=80",
    "VivoBook": "https://images.unsplash.com/photo-1611186871348-b1ce696e52c9?w=800&q=80",
    "TUF": "https://images.unsplash.com/photo-1587202372634-32705e3bf49c?w=800&q=80",
    "Swift": "https://images.unsplash.com/photo-1531297484001-80022131f5a1?w=800&q=80",
    "Predator": "https://images.unsplash.com/photo-1598550476439-6847785fcea6?w=800&q=80",
    "Aspire": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=800&q=80",
    "Nitro": "https://images.unsplash.com/photo-1600861194942-f883de0dfe96?w=800&q=80",
    "Stealth": "https://images.unsplash.com/photo-1618424181497-157f25b6ce5c?w=800&q=80",
    "Raider": "https://images.unsplash.com/photo-1587202372775-e229f172b9d7?w=800&q=80",
    "Katana": "https://images.unsplash.com/photo-1593640408182-31c70c8268f5?w=800&q=80",
    "default": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=800&q=80"
}

def get_image_url_for_laptop(name):
    # Sort models by length descending to match more specific names first
    # e.g., "MacBook Pro" before "MacBook"
    sorted_models = sorted(model_images.keys(), key=len, reverse=True)
    
    for model in sorted_models:
        if model != "default" and model.lower() in name.lower():
            return model_images[model]
            
    return model_images["default"]

def add_images():
    try:
        cat = Category.objects.get(name='Laptops')
        laptops = Product.objects.filter(category=cat)
    except Category.DoesNotExist:
        print("Laptops category not found. Did you run add_laptops.py?")
        return

    print(f"Found {laptops.count()} laptops. Downloading and attaching images...")
    
    for laptop in laptops:
        image_url = get_image_url_for_laptop(laptop.name)
        print(f"Downloading image for {laptop.name}...")
        
        req = urllib.request.Request(image_url, headers={'User-Agent': 'Mozilla/5.0'})
        
        try:
            with urllib.request.urlopen(req) as response:
                img_content = response.read()
            
            # Format a clean file name
            file_name = f"{laptop.name.replace(' ', '_').lower()}.jpg"
            
            # Delete old image if it exists to avoid clutter
            if laptop.image:
                laptop.image.delete(save=False)
                
            laptop.image.save(file_name, ContentFile(img_content), save=True)
            print(f" -> Successfully added image to {laptop.name}")
        except Exception as e:
            print(f" -> Failed to download image for {laptop.name}: {e}")

    print("Finished adding images to all laptops!")

if __name__ == '__main__':
    add_images()
