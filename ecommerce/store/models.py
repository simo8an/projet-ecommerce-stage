from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()
    # Image du produit, stockée dans MEDIA_ROOT/products/
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    stock = models.PositiveIntegerField(default=0)
    available = models.BooleanField(default=True)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class Order(models.Model):
    STATUS_CHOICES = [
        ('En attente', 'En attente'),
        ('En cours', 'En cours'),
        ('Expédiée', 'Expédiée'),
        ('Livrée', 'Livrée'),
        ('Annulée', 'Annulée'),
    ]
    
    # User and order info
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='En attente')
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Payment information
    card_number_last4 = models.CharField(max_length=4, blank=True, null=True)
    card_brand = models.CharField(max_length=50, blank=True, null=True)
    payment_method = models.CharField(max_length=50, default='Carte de crédit')
    
    # Personal information for delivery
    first_name = models.CharField(max_length=100, blank=True, null=True, verbose_name="Prénom")
    last_name = models.CharField(max_length=100, blank=True, null=True, verbose_name="Nom")
    email = models.EmailField(blank=True, null=True, verbose_name="Email")
    phone_number = models.CharField(max_length=20, blank=True, null=True, verbose_name="Numéro de téléphone")
    
    # Address information for delivery
    address = models.CharField(max_length=255, blank=True, null=True, verbose_name="Adresse")
    city = models.CharField(max_length=100, blank=True, null=True, verbose_name="Ville")
    state = models.CharField(max_length=100, blank=True, null=True, verbose_name="État/Région")
    zip_code = models.CharField(max_length=20, blank=True, null=True, verbose_name="Code postal")
    country = models.CharField(max_length=100, blank=True, null=True, verbose_name="Pays")
    
    # Additional delivery information
    delivery_instructions = models.TextField(blank=True, null=True, verbose_name="Instructions de livraison")

    def __str__(self):
        return f"Commande {self.id} - {self.user.username}"
    
    @property
    def is_ready_for_delivery(self):
        """Check if order has complete delivery information"""
        required_fields = [
            self.first_name, self.last_name, self.phone_number,
            self.address, self.city, self.zip_code, self.country
        ]
        return all(field for field in required_fields)
    
    @property
    def delivery_status_display(self):
        """Display delivery readiness status"""
        if self.is_ready_for_delivery:
            return "✅ Prêt pour livraison"
        elif self.status == 'Livrée':
            return "🚚 Livrée"
        elif self.status == 'Expédiée':
            return "📦 Expédiée"
        elif self.status == 'Annulée':
            return "❌ Annulée"
        else:
            return "⚠️ Informations manquantes"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.quantity} x {self.product.name} (Order #{self.order.id})"
    
    @property
    def subtotal(self):
        """Calculate subtotal for this order item"""
        return self.quantity * self.price

# Modèles pour le panier (sessions)
class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='carts', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    checked_out = models.BooleanField(default=False)

    def __str__(self):
        return f"Panier {self.id} de {self.user.username if self.user else 'Anonymous'}"
    
    @classmethod
    def get_active_cart(cls, user):
        """Get or create active cart for user"""
        cart, created = cls.objects.get_or_create(
            user=user, 
            checked_out=False,
            defaults={'user': user}
        )
        return cart

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey('Product', on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    @property
    def subtotal(self):
        return self.product.price * self.quantity

    def __str__(self):
        return f"{self.quantity} x {self.product.name} (panier {self.cart.id})"

class DeliveryInfo(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    adresse = models.CharField(max_length=255)
    ville = models.CharField(max_length=100)
    code_postal = models.CharField(max_length=20)
    pays = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nom} {self.prenom} ({self.ville})"