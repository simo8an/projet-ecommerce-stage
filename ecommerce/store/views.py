from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Category, Product, Cart, CartItem, Order, OrderItem, DeliveryInfo
from django.contrib import messages
from .forms import ContactForm, RegisterForm, PaymentInfoForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.http import JsonResponse
from django.views.decorators.http import require_POST

# Page d'accueil : liste des catégories et produits
def home(request):
    """Page des produits uniquement"""
    products = Product.objects.all()
    return render(request, 'store/products.html', {'products': products})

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
    
    # Create order with explicit status
    order = Order.objects.create(
        user=request.user,
        status='En attente'  # Explicitly set status for new orders
    )
    total = 0
    
    for item in cart.items.all():
        OrderItem.objects.create(
            order=order, 
            product=item.product, 
            quantity=item.quantity, 
            price=item.product.price
        )
        total += item.product.price * item.quantity
    
    order.total = total
    order.save()
    
    cart.checked_out = True
    cart.save()
    
    if 'cart_id' in request.session:
        del request.session['cart_id']
    
    messages.success(request, f"Commande #{order.id} passée avec succès.")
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
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Process the form data
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']
            
            # Here you would typically send an email
            # For now, just show a success message
            messages.success(request, 'Votre message a été envoyé avec succès!')
            return redirect('contact')
    else:
        form = ContactForm()
    
    return render(request, 'store/contact.html', {'form': form})

# Panier
@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user, checked_out=False)
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        cart_item.quantity = quantity  # Always set, never increment
        cart_item.save()
        messages.success(request, f'{product.name} ajouté au panier.')
        return redirect('payment_info')  # Or wherever you want to go next
    return redirect('product_detail', id=product_id)

@login_required
def cart_detail(request):
    cart, created = Cart.objects.get_or_create(user=request.user, checked_out=False)
    return render(request, 'store/cart.html', {'cart': cart})

def clear_cart(request):
    if request.user.is_authenticated:
        Cart.objects.filter(user=request.user, checked_out=False).delete()
    messages.success(request, 'Panier vidé avec succès.')
    return redirect('cart_detail')

@login_required
def update_cart_item(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0:
            cart_item.quantity = quantity
            cart_item.save()
            messages.success(request, 'Quantité mise à jour.')
        else:
            cart_item.delete()
            messages.success(request, 'Article supprimé du panier.')
    
    return redirect('cart_detail')

@login_required
def remove_cart_item(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    cart_item.delete()
    messages.success(request, 'Article supprimé du panier.')
    return redirect('cart_detail')

@login_required
def passer_commande(request):
    cart = get_object_or_404(Cart, user=request.user, checked_out=False)
    if cart.items.count() == 0:
        messages.error(request, "Votre panier est vide.")
        return redirect('cart_detail')
    
    return redirect('payment_info')

@login_required
def payment_info(request):
    try:
        # Get product_id from URL parameters
        product_id = request.GET.get('product_id')
        
        if product_id:
            # Add product to cart first
            product = get_object_or_404(Product, id=product_id)
            cart, created = Cart.objects.get_or_create(user=request.user, checked_out=False)
            cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
            
            if not created:
                cart_item.quantity += 1
            else:
                cart_item.quantity = 1
            cart_item.save()
        
        cart = get_object_or_404(Cart, user=request.user, checked_out=False)
        cart_items = cart.items.all()
        
        if not cart_items.exists():
            messages.error(request, "Votre panier est vide. Veuillez ajouter des produits avant de procéder au paiement.")
            return redirect('home')
        
        total = sum(item.subtotal for item in cart_items)
        
        if request.method == 'POST':
            form = PaymentInfoForm(request.POST)
            if form.is_valid():
                request.session['payment_info'] = form.cleaned_data
                return redirect('localisation_info')
            else:
                messages.error(request, "Veuillez corriger les erreurs dans le formulaire de paiement.")
        else:
            form = PaymentInfoForm()
        
        return render(request, 'store/payment_info.html', {
            'form': form, 
            'cart_items': cart_items, 
            'total': total
        })
    except Exception as e:
        messages.error(request, f"Une erreur s'est produite: {e}")
        return redirect('home')

def commande_confirmee(request):
    """Confirmation page after successful order"""
    return render(request, 'store/commande_confirmee.html')

def localisation_info(request):
    if request.method == 'POST':
        nom = request.POST.get('nom')
        prenom = request.POST.get('prenom')
        adresse = request.POST.get('adresse')
        ville = request.POST.get('ville')
        code_postal = request.POST.get('code_postal')
        pays = request.POST.get('pays')
        telephone = request.POST.get('telephone')
        DeliveryInfo.objects.create(
            user=request.user,
            nom=nom,
            prenom=prenom,
            adresse=adresse,
            ville=ville,
            code_postal=code_postal,
            pays=pays,
            telephone=telephone
        )
        return render(request, 'store/commande_confirmee.html', {
            'nom': nom,
            'prenom': prenom,
            'adresse': adresse,
            'ville': ville,
            'code_postal': code_postal,
            'pays': pays,
            'telephone': telephone,
        })
    return render(request, 'store/localisation_info.html')

def accueil(request):
    """Page d'accueil avec présentation de l'entreprise"""
    return render(request, 'store/home.html')

def cart_count(request):
    try:
        if not request.user.is_authenticated:
            return JsonResponse({'count': 0, 'error': 'User not authenticated'})
        
        # Get the active cart (not checked out)
        cart = Cart.objects.filter(user=request.user, checked_out=False).first()
        count = cart.items.count() if cart else 0
        return JsonResponse({'count': count})
    except Exception as e:
        return JsonResponse({'count': 0, 'error': str(e)})

@require_POST
def ajax_add_to_cart(request):
    try:
        if not request.user.is_authenticated:
            return JsonResponse({'success': False, 'error': 'User not authenticated'}, status=401)
        
        product_id = request.POST.get('product_id')
        if not product_id:
            return JsonResponse({'success': False, 'error': 'No product_id'}, status=400)
        
        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Product not found'}, status=404)
        
        # Get or create active cart using the model method
        cart = Cart.get_active_cart(request.user)
        
        # Get or create cart item
        cart_item, created = CartItem.objects.get_or_create(
            cart=cart, 
            product=product,
            defaults={'quantity': 1}
        )
        
        if not created:
            cart_item.quantity += 1
        else:
            cart_item.quantity = 1
        
        cart_item.save()
        
        # Get updated count
        count = cart.items.count()
        return JsonResponse({'success': True, 'count': count})
        
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)
