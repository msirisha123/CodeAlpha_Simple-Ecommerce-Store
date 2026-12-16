from decimal import Decimal
from .models import Product

class Cart:
    def __init__(self, request):
        self.session = request.session
        self.cart = self.session.setdefault("cart", {})

    def add(self, product, quantity=1, override=False):
        key = str(product.id)
        current = int(self.cart.get(key, 0))
        new_qty = int(quantity) if override else current + int(quantity)
        if new_qty <= 0:
            self.cart.pop(key, None)
        else:
            self.cart[key] = min(new_qty, product.stock)
        self.save()

    def remove(self, product):
        self.cart.pop(str(product.id), None)
        self.save()

    def save(self):
        self.session["cart"] = self.cart
        self.session.modified = True

    def items(self):
        ids = [int(k) for k in self.cart.keys()]
        products = Product.objects.filter(id__in=ids, available=True)
        for product in products:
            quantity = int(self.cart.get(str(product.id), 0))
            if quantity:
                yield {"product": product, "quantity": quantity, "total": product.price * quantity}

    def total(self):
        return sum((item["total"] for item in self.items()), Decimal("0.00"))

    def clear(self):
        self.session["cart"] = {}
        self.session.modified = True
