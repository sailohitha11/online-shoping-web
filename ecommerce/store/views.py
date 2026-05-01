from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from .models import Product, Order, OrderItem, Category


# ─── Home ────────────────────────────────────────────────────────────────────

def home(request):
    categories = Category.objects.all()
    category_id = request.GET.get('category')
    query = request.GET.get('q', '')
    products = Product.objects.all()
    if category_id:
        products = products.filter(category_id=category_id)
    if query:
        products = products.filter(name__icontains=query)
    return render(request, 'home.html', {
        'products': products,
        'categories': categories,
        'selected_category': category_id,
        'query': query,
    })


# ─── Product Detail ───────────────────────────────────────────────────────────

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    related = Product.objects.filter(category=product.category).exclude(pk=pk)[:4]
    return render(request, 'product.html', {'product': product, 'related': related})


# ─── Cart (session-based) ─────────────────────────────────────────────────────

def cart(request):
    cart_items = []
    total = 0
    cart = request.session.get('cart', {})
    for pid, qty in cart.items():
        try:
            product = Product.objects.get(pk=int(pid))
            subtotal = product.price * qty
            total += subtotal
            cart_items.append({'product': product, 'qty': qty, 'subtotal': subtotal})
        except Product.DoesNotExist:
            pass
    return render(request, 'cart.html', {'cart_items': cart_items, 'total': total})


def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = request.session.get('cart', {})
    key = str(pk)
    cart[key] = cart.get(key, 0) + 1
    request.session['cart'] = cart
    messages.success(request, f'"{product.name}" added to cart!')
    return redirect(request.META.get('HTTP_REFERER', '/'))


def update_cart(request, pk):
    qty = int(request.POST.get('quantity', 1))
    cart = request.session.get('cart', {})
    key = str(pk)
    if qty <= 0:
        cart.pop(key, None)
    else:
        cart[key] = qty
    request.session['cart'] = cart
    return redirect('cart')


def remove_from_cart(request, pk):
    cart = request.session.get('cart', {})
    cart.pop(str(pk), None)
    request.session['cart'] = cart
    return redirect('cart')


# ─── Checkout & Order ─────────────────────────────────────────────────────────

@login_required
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart')

    cart_items = []
    total = 0
    for pid, qty in cart.items():
        try:
            product = Product.objects.get(pk=int(pid))
            subtotal = product.price * qty
            total += subtotal
            cart_items.append({'product': product, 'qty': qty, 'subtotal': subtotal})
        except Product.DoesNotExist:
            pass

    if request.method == 'POST':
        address = request.POST.get('address', '')
        phone = request.POST.get('phone', '')
        order = Order.objects.create(
            user=request.user,
            shipping_address=address,
            phone=phone,
            total_price=total,
            status='pending',
        )
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                quantity=item['qty'],
                price=item['product'].price,
            )
        request.session['cart'] = {}
        messages.success(request, 'Order placed successfully!')
        return redirect('order_success', pk=order.pk)

    return render(request, 'checkout.html', {'cart_items': cart_items, 'total': total})


@login_required
def order_success(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'order_success.html', {'order': order})


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'my_orders.html', {'orders': orders})


# ─── Auth ─────────────────────────────────────────────────────────────────────

def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome, {user.username}! Account created.')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})
