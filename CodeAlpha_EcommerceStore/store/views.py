from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from .cart import Cart
from .forms import CheckoutForm, RegisterForm
from .models import Product, Order, OrderItem

def home(request):
    products = Product.objects.filter(available=True)
    q = request.GET.get("q", "").strip()
    if q:
        products = products.filter(name__icontains=q)
    return render(request, "store/home.html", {"products": products, "query": q})

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, available=True)
    return render(request, "store/product_detail.html", {"product": product})

def cart_detail(request):
    cart = Cart(request)
    return render(request, "store/cart.html", {"items": list(cart.items()), "total": cart.total()})

def cart_add(request, product_id):
    product = get_object_or_404(Product, id=product_id, available=True)
    if request.method == "POST":
        qty = max(1, int(request.POST.get("quantity", 1)))
        Cart(request).add(product, qty)
        messages.success(request, f"{product.name} added to your cart.")
    return redirect("cart")

def cart_update(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == "POST":
        try:
            qty = int(request.POST.get("quantity", 1))
        except ValueError:
            qty = 1
        Cart(request).add(product, qty, override=True)
    return redirect("cart")

def cart_remove(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == "POST":
        Cart(request).remove(product)
    return redirect("cart")

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account has been created.")
            return redirect("home")
    else:
        form = RegisterForm()
    return render(request, "registration/register.html", {"form": form})

@login_required
def checkout(request):
    cart = Cart(request)
    items = list(cart.items())
    if not items:
        messages.info(request, "Your cart is empty.")
        return redirect("home")
    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                order = Order.objects.create(
                    user=request.user, full_name=form.cleaned_data["full_name"],
                    email=form.cleaned_data["email"], address=form.cleaned_data["address"],
                    total=cart.total())
                for item in items:
                    product = Product.objects.select_for_update().get(pk=item["product"].pk)
                    if product.stock < item["quantity"]:
                        messages.error(request, f"Not enough stock for {product.name}.")
                        order.delete()
                        return redirect("cart")
                    OrderItem.objects.create(order=order, product=product,
                        product_name=product.name, price=product.price, quantity=item["quantity"])
                    product.stock -= item["quantity"]
                    product.save(update_fields=["stock"])
            cart.clear()
            return redirect("order_success", order_id=order.id)
    else:
        form = CheckoutForm(initial={"full_name": request.user.get_full_name() or request.user.username,
                                     "email": request.user.email})
    return render(request, "store/checkout.html", {"form": form, "items": items, "total": cart.total()})

@login_required
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, "store/order_success.html", {"order": order})

@login_required
def order_history(request):
    orders = request.user.orders.prefetch_related("items").all()
    return render(request, "store/orders.html", {"orders": orders})
