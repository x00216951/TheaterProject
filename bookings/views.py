from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from .models import Product, Basket, BasketItem
from django.contrib.auth.decorators import login_required

def get_or_create_basket(request):
    if request.user.is_authenticated:
        basket, created = Basket.objects.get_or_create(user=request.user)
    else:
        basket = request.session.get('basket', {})
    return basket

def basket_view(request):
    basket = get_or_create_basket(request)
    return render(request, 'basket.html', {'basket': basket})

def add_to_basket(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    basket = get_or_create_basket(request)

    if request.user.is_authenticated:
        item, created = BasketItem.objects.get_or_create(basket=basket, product=product)
        item.quantity += 1
        item.save()
    else:
        basket[str(product_id)] = basket.get(str(product_id), 0) + 1
        request.session['basket'] = basket

    return JsonResponse({'success': True})

def remove_from_basket(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    basket = get_or_create_basket(request)

    if request.user.is_authenticated:
        item = BasketItem.objects.filter(basket=basket, product=product).first()
        if item:
            item.delete()
    else:
        basket.pop(str(product_id), None)
        request.session['basket'] = basket

    return redirect('basket')
