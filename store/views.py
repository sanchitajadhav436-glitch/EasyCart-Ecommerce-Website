from decimal import Decimal
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from .forms import RegisterForm
from .models import Product, Order, OrderItem

def _cart_details(request):
    cart_data = request.session.get("cart", {})
    items = []
    total = Decimal("0.00")
    for product_id, quantity in cart_data.items():
        product = Product.objects.filter(id=product_id).first()
        if product and quantity > 0:
            line_total = product.price * quantity
            items.append({"product": product, "quantity": quantity, "line_total": line_total})
            total += line_total
    return items, total

def home(request):
    products = Product.objects.all().order_by("id")
    return render(request, "store/home.html", {"products": products})

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, "store/product_detail.html", {"product": product})

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart_data = request.session.get("cart", {})
    key = str(product.id)
    current = cart_data.get(key, 0)
    if current < product.stock:
        cart_data[key] = current + 1
        request.session["cart"] = cart_data
        messages.success(request, f"{product.name} added to your cart.")
    else:
        messages.error(request, "Sorry, this product is out of stock.")
    return redirect("cart")

def cart(request):
    items, total = _cart_details(request)
    return render(request, "store/cart.html", {"items": items, "total": total})

def remove_from_cart(request, product_id):
    cart_data = request.session.get("cart", {})
    cart_data.pop(str(product_id), None)
    request.session["cart"] = cart_data
    messages.info(request, "Item removed from cart.")
    return redirect("cart")

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account was created successfully.")
            return redirect("home")
    else:
        form = RegisterForm()
    return render(request, "store/register.html", {"form": form})

@login_required
def checkout(request):
    items, total = _cart_details(request)
    if not items:
        messages.error(request, "Your cart is empty.")
        return redirect("home")
    if request.method == "POST":
        with transaction.atomic():
            # Recheck stock before creating the order.
            for item in items:
                product = Product.objects.select_for_update().get(id=item["product"].id)
                if product.stock < item["quantity"]:
                    messages.error(request, f"Not enough stock for {product.name}.")
                    return redirect("cart")
            order = Order.objects.create(user=request.user, total=total)
            for item in items:
                product = Product.objects.get(id=item["product"].id)
                OrderItem.objects.create(
                    order=order, product=product,
                    quantity=item["quantity"], price=product.price
                )
                product.stock -= item["quantity"]
                product.save()
        request.session["cart"] = {}
        return redirect("order_success", order_id=order.id)
    return render(request, "store/checkout.html", {"items": items, "total": total})

@login_required
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, "store/order_success.html", {"order": order})

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "store/my_orders.html", {"orders": orders})
