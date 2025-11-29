from django.contrib import admin
from django.urls import path
from django.shortcuts import redirect
from django.utils.html import format_html
from .models import Order

class CustomAdminSite(admin.AdminSite):
    site_header = "Administration des Commandes"
    site_title = "Admin Commandes"
    index_title = "Gestion des Commandes"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('commandes/', self.admin_view(self.commande_view), name='commande_view'),
        ]
        return custom_urls + urls

    def commande_view(self, request):
        """Custom view for commande management"""
        return redirect('admin:store_order_changelist')

    def index(self, request, extra_context=None):
        """Custom index with commande button"""
        extra_context = extra_context or {}
        extra_context['commande_button'] = format_html(
            '<a href="{}" style="background-color: #007bff; color: white; padding: 10px 20px; border-radius: 6px; text-decoration: none; font-size: 14px; font-weight: bold; display: inline-block; margin: 10px 0;">📋 GÉRER LES COMMANDES</a>',
            '/admin/store/order/'
        )
        return super().index(request, extra_context)

# Create custom admin site instance
custom_admin_site = CustomAdminSite()

# Register your models with the custom admin site
from .models import Category, Product, Order, OrderItem, Cart, CartItem
custom_admin_site.register(Category)
custom_admin_site.register(Product)
custom_admin_site.register(Order)
custom_admin_site.register(OrderItem)
custom_admin_site.register(Cart)
custom_admin_site.register(CartItem) 