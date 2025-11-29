from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('home/', views.home, name='home'),
    path('categorie/<slug:slug>/', views.category_detail, name='category_detail'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    # Panier
    path('panier/', views.cart_detail, name='cart_detail'),
    path('panier/ajouter/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('panier/modifier/<int:item_id>/', views.update_cart_item, name='update_cart_item'),
    path('panier/supprimer/<int:item_id>/', views.remove_cart_item, name='remove_cart_item'),
    path('panier/vider/', views.clear_cart, name='clear_cart'),
    path('cart/count/', views.cart_count, name='cart_count'),
    path('cart/add/', views.ajax_add_to_cart, name='ajax_add_to_cart'),
    # Commandes
    path('commandes/', views.order_list, name='order_list'),
    path('checkout/', views.checkout, name='checkout'),
    # Auth
    path('inscription/', views.register_view, name='register'),
    path('connexion/', views.login_view, name='login'),
    path('deconnexion/', views.logout_view, name='logout'),
    path('commander/', views.passer_commande, name='passer_commande'),
    path('paiement/', views.payment_info, name='payment_info'),
    # Confirmation page
    path('commande/confirmee/', views.commande_confirmee, name='commande_confirmee'),
    path('localisation-info/', views.localisation_info, name='localisation_info'),
]
