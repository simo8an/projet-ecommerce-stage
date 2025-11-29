from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Category, Product, Cart, CartItem, Order, OrderItem
from django.contrib import messages
from .forms import ContactForm, RegisterForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator

# Page d'accueil : liste des catégories et produits
def home(request):
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    return render(request, 'store/home.html', {'categories': categories, 'products': products})

# Navigation par catégorie
def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = category.products.filter(available=True)
    return render(request, 'store/category_detail.html', {'category': category, 'products': products})

def about(request):
    return render(request, 'store/about.html')

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'store/product_detail.html', {'product': product})

# Commandes
@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'store/order_list.html', {'orders': orders})

@login_required
def checkout(request):
    cart = get_object_or_404(Cart, user=request.user, checked_out=False)
    if cart.items.count() == 0:
        messages.error(request, "Votre panier est vide.")
        return redirect('cart_detail')
    order = Order.objects.create(user=request.user)
    total = 0
    for item in cart.items.all():
        OrderItem.objects.create(order=order, product=item.product, quantity=item.quantity, price=item.product.price)
        total += item.product.price * item.quantity
    order.total = total
    order.save()
    cart.checked_out = True
    cart.save()
    del request.session['cart_id']
    messages.success(request, "Commande passée avec succès.")
    return redirect('order_list')

# Authentification

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'store/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'store/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # Ici tu pourrais envoyer un email ou stocker le message
            messages.success(request, "Merci pour votre message ! Nous vous répondrons rapidement.")
            form = ContactForm()  # Réinitialise le formulaire après envoi
    else:
        form = ContactForm()
    return render(request, "store/contact.html", {"form": form})

# Panier lié à l'utilisateur
@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, _ = Cart.objects.get_or_create(user=request.user, checked_out=False)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity += int(request.POST.get('quantity', 1))
    else:
        cart_item.quantity = int(request.POST.get('quantity', 1))
    cart_item.save()
    messages.success(request, f"{product.name} ajouté au panier.")
    return redirect('cart_detail')

@login_required
def cart_detail(request):
    cart, _ = Cart.objects.get_or_create(user=request.user, checked_out=False)
    cart_items = cart.items.all()
    total = sum(item.subtotal for item in cart_items)
    return render(request, 'store/cart.html', {'cart_items': cart_items, 'total': total})

@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    cart_item.delete()
    messages.success(request, "Produit retiré du panier.")
    return redirect('cart_detail')

def clear_cart(request):
    cart = get_object_or_404(Cart, user=request.user, checked_out=False)
    cart.items.all().delete()
    messages.success(request, "Panier vidé.")
    return redirect('cart_detail')

@login_required
def update_cart_item(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user, cart__checked_out=False)
    if request.method == "POST":
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0:
            cart_item.quantity = quantity
            cart_item.save()
            messages.success(request, "Quantité mise à jour.")
        else:
            cart_item.delete()
            messages.success(request, "Article supprimé du panier.")
    return redirect('cart_detail')

@login_required
def remove_cart_item(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user, cart__checked_out=False)
    cart_item.delete()
    messages.success(request, "Article supprimé du panier.")
    return redirect('cart_detail')
