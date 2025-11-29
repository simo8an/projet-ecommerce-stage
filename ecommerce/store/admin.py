from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from django.utils import timezone
from datetime import timedelta
from .models import Category, Product, Order, OrderItem, Cart, CartItem, DeliveryInfo

# Inline for OrderItem with better display
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    fields = ('product', 'quantity', 'price')
    readonly_fields = ('price',)
    autocomplete_fields = ['product']

# Custom admin for Category
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'product_count')
    search_fields = ('name',)
    
    def product_count(self, obj):
        return obj.products.count()
    product_count.short_description = 'Nombre de produits'

# Custom admin for Product
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price_display', 'stock', 'available', 'image_preview')
    list_filter = ('category', 'available')
    search_fields = ('name', 'description')
    autocomplete_fields = ['category']
    readonly_fields = ('image_preview',)
    
    def price_display(self, obj):
        return f"{obj.price} DH"
    price_display.short_description = 'Prix'
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 50px; max-width: 50px;" />', obj.image.url)
        return "Aucune image"
    image_preview.short_description = 'Aperçu'

# Custom admin for Order with complete delivery information display
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status_display', 'delivery_ready_display', 'total_display', 'created_at', 'customer_info', 'delivery_address', 'is_new_order', 'order_details_link')
    list_filter = ('status', 'created_at', 'user', 'country')
    search_fields = ('user__username', 'user__email', 'id', 'first_name', 'last_name', 'phone_number', 'city')
    readonly_fields = ('created_at', 'total', 'order_summary', 'delivery_summary', 'delivery_status_display', 'complete_delivery_info')
    inlines = [OrderItemInline]
    date_hierarchy = 'created_at'
    list_per_page = 20
    
    # Add actions for bulk operations
    actions = ['mark_as_processing', 'mark_as_shipped', 'mark_as_delivered', 'mark_as_cancelled']
    
    fieldsets = (
        ('Informations de base', {
            'fields': ('user', 'status', 'created_at', 'total')
        }),
        ('Informations client', {
            'fields': ('first_name', 'last_name', 'email', 'phone_number')
        }),
        ('Adresse de livraison', {
            'fields': ('address', 'city', 'state', 'zip_code', 'country')
        }),
        ('Instructions de livraison', {
            'fields': ('delivery_instructions',)
        }),
        ('Informations de paiement', {
            'fields': ('card_number_last4', 'card_brand', 'payment_method')
        }),
        ('Résumé', {
            'fields': ('order_summary', 'delivery_summary', 'delivery_status_display', 'complete_delivery_info'),
            'classes': ('collapse',)
        })
    )
    
    def status_display(self, obj):
        colors = {
            'En attente': 'warning',
            'En cours': 'info',
            'Expédiée': 'primary',
            'Livrée': 'success',
            'Annulée': 'danger'
        }
        color = colors.get(obj.status, 'secondary')
        return format_html('<span class="badge bg-{}">{}</span>', color, obj.status)
    status_display.short_description = 'Statut'
    
    def delivery_ready_display(self, obj):
        if obj.is_ready_for_delivery:
            return format_html('<span class="badge bg-success">✓ Prêt pour livraison</span>')
        else:
            return format_html('<span class="badge bg-warning">⚠ Informations manquantes</span>')
    delivery_ready_display.short_description = 'Livraison'
    
    def total_display(self, obj):
        return f"{obj.total} DH"
    total_display.short_description = 'Total'
    
    def customer_info(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    customer_info.short_description = 'Client'
    
    def delivery_address(self, obj):
        return f"{obj.address}, {obj.city}"
    delivery_address.short_description = 'Adresse'
    
    def is_new_order(self, obj):
        if obj.created_at >= timezone.now() - timedelta(hours=24):
            return format_html('<span class="badge bg-danger">Nouveau</span>')
        return ""
    is_new_order.short_description = 'Nouveau'
    
    def order_details_link(self, obj):
        url = reverse('admin:store_order_change', args=[obj.id])
        return format_html('<a href="{}" class="btn btn-sm btn-primary">Modifier</a>', url)
    order_details_link.short_description = 'Actions'
    
    def order_summary(self, obj):
        items = obj.orderitem_set.all()
        summary = []
        for item in items:
            summary.append(f"• {item.product.name} x{item.quantity} = {item.quantity * item.price} DH")
        return mark_safe('<br>'.join(summary))
    order_summary.short_description = 'Résumé de la commande'
    
    def delivery_summary(self, obj):
        return f"""
        <strong>Client:</strong> {obj.first_name} {obj.last_name}<br>
        <strong>Téléphone:</strong> {obj.phone_number}<br>
        <strong>Email:</strong> {obj.email}<br>
        <strong>Adresse:</strong> {obj.address}<br>
        <strong>Ville:</strong> {obj.city}<br>
        <strong>Code postal:</strong> {obj.zip_code}<br>
        <strong>Pays:</strong> {obj.country}
        """
    delivery_summary.short_description = 'Informations de livraison'
    
    def delivery_status_display(self, obj):
        if obj.is_ready_for_delivery:
            return format_html('<div class="alert alert-success"><strong>✓ Prêt pour livraison</strong><br>Toutes les informations de livraison sont complètes.</div>')
        else:
            missing = []
            if not obj.first_name: missing.append("Prénom")
            if not obj.last_name: missing.append("Nom")
            if not obj.phone_number: missing.append("Téléphone")
            if not obj.address: missing.append("Adresse")
            if not obj.city: missing.append("Ville")
            if not obj.zip_code: missing.append("Code postal")
            if not obj.country: missing.append("Pays")
            
            return format_html('<div class="alert alert-warning"><strong>⚠ Informations manquantes:</strong><br>{}</div>', ', '.join(missing))
    delivery_status_display.short_description = 'Statut de livraison'
    
    def complete_delivery_info(self, obj):
        return f"""
        <div class="card">
            <div class="card-header">
                <h5> Informations complètes de livraison</h5>
            </div>
            <div class="card-body">
                <div class="row">
                    <div class="col-md-6">
                        <h6>👤 Informations client</h6>
                        <p><strong>Prénom:</strong> {obj.first_name}</p>
                        <p><strong>Nom:</strong> {obj.last_name}</p>
                        <p><strong>Email:</strong> {obj.email}</p>
                        <p><strong>Téléphone:</strong> {obj.phone_number}</p>
                    </div>
                    <div class="col-md-6">
                        <h6>📍 Adresse de livraison</h6>
                        <p><strong>Adresse:</strong> {obj.address}</p>
                        <p><strong>Ville:</strong> {obj.city}</p>
                        <p><strong>État/Région:</strong> {obj.state}</p>
                        <p><strong>Code postal:</strong> {obj.zip_code}</p>
                        <p><strong>Pays:</strong> {obj.country}</p>
                    </div>
                </div>
                <div class="row mt-3">
                    <div class="col-12">
                        <h6>📝 Instructions de livraison</h6>
                        <p><strong>Instructions:</strong> {obj.delivery_instructions or 'Aucune instruction'}</p>
                    </div>
                </div>
                <div class="row mt-3">
                    <div class="col-12">
                        <h6>💳 Informations de paiement</h6>
                        <p><strong>Méthode:</strong> {obj.payment_method}</p>
                        <p><strong>Carte:</strong> {obj.card_brand} ****{obj.card_number_last4}</p>
                    </div>
                </div>
            </div>
        </div>
        """
    complete_delivery_info.short_description = 'Détails complets'
    
    # Admin actions for bulk operations
    def mark_as_processing(self, request, queryset):
        updated = queryset.update(status='En cours')
        self.message_user(request, f'{updated} commande(s) marquée(s) comme "En cours".')
    mark_as_processing.short_description = "Marquer comme 'En cours'"
    
    def mark_as_shipped(self, request, queryset):
        updated = queryset.update(status='Expédiée')
        self.message_user(request, f'{updated} commande(s) marquée(s) comme "Expédiée".')
    mark_as_shipped.short_description = "Marquer comme 'Expédiée'"
    
    def mark_as_delivered(self, request, queryset):
        updated = queryset.update(status='Livrée')
        self.message_user(request, f'{updated} commande(s) marquée(s) comme "Livrée".')
    mark_as_delivered.short_description = "Marquer comme 'Livrée'"
    
    def mark_as_cancelled(self, request, queryset):
        updated = queryset.update(status='Annulée')
        self.message_user(request, f'{updated} commande(s) marquée(s) comme "Annulée".')
    mark_as_cancelled.short_description = "Marquer comme 'Annulée'"

# Custom admin for OrderItem
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'quantity', 'price_display', 'subtotal_display')
    list_filter = ('order__status', 'product__category')
    search_fields = ('order__id', 'product__name')
    autocomplete_fields = ['order', 'product']
    
    def price_display(self, obj):
        return f"{obj.price} DH"
    price_display.short_description = 'Prix'
    
    def subtotal_display(self, obj):
        return f"{obj.quantity * obj.price} DH"
    subtotal_display.short_description = 'Sous-total'

# Custom admin for Cart
@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('user', 'created_at', 'checked_out', 'item_count', 'total_display')
    list_filter = ('checked_out', 'created_at')
    search_fields = ('user__username', 'user__email')
    
    def item_count(self, obj):
        return obj.items.count()
    item_count.short_description = 'Articles'
    
    def total_display(self, obj):
        total = sum(item.subtotal for item in obj.items.all())
        return f"{total} DH"
    total_display.short_description = 'Total'

# Custom admin for CartItem
@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('cart', 'product', 'quantity', 'subtotal_display')
    list_filter = ('product__category',)
    search_fields = ('product__name', 'cart__user__username')
    autocomplete_fields = ['cart', 'product']
    
    def subtotal_display(self, obj):
        return f"{obj.quantity * obj.product.price} DH"
    subtotal_display.short_description = 'Sous-total'

@admin.register(DeliveryInfo)
class DeliveryInfoAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'ville', 'code_postal', 'pays', 'telephone', 'user', 'date_created')
    search_fields = ('nom', 'prenom', 'ville', 'code_postal', 'pays', 'telephone', 'user__username')
