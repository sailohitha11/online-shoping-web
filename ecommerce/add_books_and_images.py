import os
import django
import urllib.request
import urllib.parse
from django.core.files.base import ContentFile

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from store.models import Category, Product

# List of books to add
new_books_data = [
    ("The Hobbit", "A classic fantasy novel by J.R.R. Tolkien.", 14.99),
    ("Dune", "A science fiction masterpiece by Frank Herbert.", 19.99),
    ("Harry Potter and the Sorcerer's Stone", "The boy who lived, by J.K. Rowling.", 10.99),
    ("The Lord of the Rings", "The epic fantasy trilogy by J.R.R. Tolkien.", 29.99),
    ("Fahrenheit 451", "A dystopian novel by Ray Bradbury.", 12.50),
    ("The Alchemist", "A philosophical book by Paulo Coelho.", 15.00),
    ("Brave New World", "A dystopian social science fiction novel by Aldous Huxley.", 13.50),
    ("The Da Vinci Code", "A mystery thriller novel by Dan Brown.", 11.99),
    ("Sapiens", "A Brief History of Humankind by Yuval Noah Harari.", 22.00)
]

def add_books_and_images():
    cat, _ = Category.objects.get_or_create(name='Books')

    # 1. Add the new books to the database
    print("Adding new books to the database...")
    for title, desc, price in new_books_data:
        Product.objects.get_or_create(
            name=title,
            defaults={
                'description': desc,
                'price': price,
                'stock': 50,
                'category': cat,
            }
        )

    # 2. Fetch all books and download their covers from Open Library
    books = Product.objects.filter(category=cat)
    print(f"\nFound {books.count()} books. Downloading covers...")

    for book in books:
        print(f"Downloading cover for {book.name}...")
        
        # Format the title for the Open Library API (e.g., "The Great Gatsby" -> "The+Great+Gatsby")
        formatted_title = urllib.parse.quote_plus(book.name)
        cover_url = f"https://covers.openlibrary.org/b/title/{formatted_title}-L.jpg"
        
        req = urllib.request.Request(cover_url, headers={'User-Agent': 'Mozilla/5.0'})
        
        try:
            with urllib.request.urlopen(req) as response:
                img_content = response.read()
            
            # If the image is very small (e.g., 1x1 pixel), Open Library couldn't find it.
            # But usually it returns a fallback image. We will save whatever it returns.
            if len(img_content) > 1000: # Ensure it's a real image and not an empty fallback
                file_name = f"{book.name.replace(' ', '_').lower()}_cover.jpg"
                
                # Delete old image if it exists to avoid clutter
                if book.image:
                    book.image.delete(save=False)
                    
                book.image.save(file_name, ContentFile(img_content), save=True)
                print(f" -> Successfully added cover to {book.name}")
            else:
                print(f" -> Could not find a high-quality cover for {book.name} on Open Library.")
        except Exception as e:
            print(f" -> Failed to download cover for {book.name}: {e}")

    print("\nFinished updating books and their covers!")

if __name__ == '__main__':
    add_books_and_images()
