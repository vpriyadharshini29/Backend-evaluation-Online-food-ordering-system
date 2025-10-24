
from django.shortcuts import render, get_object_or_404, redirect
from .models import MenuItem, Order, OrderItem, Restaurant
from .forms import CheckoutForm
from django.urls import reverse
from decimal import Decimal

def menu_list(request):
    restaurants = Restaurant.objects.prefetch_related('items').all()
    context = {'restaurants': restaurants}
    return render(request, 'menu/menu_list.html', context)

def item_detail(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    return render(request, 'menu/item_detail.html', {'item': item})

def _get_cart(request):
    return request.session.setdefault('cart', {})

def cart_add(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    cart = _get_cart(request)
    strpk = str(pk)
    cart[strpk] = cart.get(strpk, 0) + 1
    request.session.modified = True
    return redirect('view_cart')

def cart_remove(request, pk):
    cart = _get_cart(request)
    strpk = str(pk)
    if strpk in cart:
        del cart[strpk]
        request.session.modified = True
    return redirect('view_cart')

def view_cart(request):
    cart = _get_cart(request)
    items = []
    total = Decimal('0.00')
    for pk, qty in cart.items():
        try:
            menu_item = MenuItem.objects.get(pk=int(pk))
        except MenuItem.DoesNotExist:
            continue
        line_total = menu_item.price * qty
        total += line_total
        items.append({'item': menu_item, 'quantity': qty, 'line_total': line_total})
    return render(request, 'menu/cart.html', {'items': items, 'total': total})

def checkout(request):
    cart = _get_cart(request)
    if not cart:
        return redirect('menu_list')
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
            )
            total = Decimal('0.00')
            for pk, qty in cart.items():
                menu_item = MenuItem.objects.get(pk=int(pk))
                oi = OrderItem.objects.create(order=order, item=menu_item, quantity=qty, price=menu_item.price)
                total += menu_item.price * qty
            order.total = total
            order.paid = True  # simulate payment success
            order.save()
            request.session['cart'] = {}
            return redirect('order_success', pk=order.pk)
    else:
        form = CheckoutForm()
    return render(request, 'menu/checkout.html', {'form': form})

def order_success(request, pk):
    order = get_object_or_404(Order, pk=pk)
    return render(request, 'menu/order_success.html', {'order': order})
