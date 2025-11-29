# Diagramme de Séquence - Mermaid

```mermaid
sequenceDiagram
    participant C as Client
    participant IW as Interface Web
    participant VD as Vue Django
    participant MC as Modèle Cart
    participant MP as Modèle Product
    participant MO as Modèle Order
    participant MOI as Modèle OrderItem
    participant BD as Base de Données
    
    Note over C,BD: Consultation des Produits
    C->>IW: Consulter la liste des produits
    IW->>VD: home(request)
    VD->>MP: Product.objects.all()
    MP->>BD: SELECT * FROM store_product
    BD-->>MP: Liste des produits
    MP-->>VD: QuerySet des produits
    VD-->>IW: Rendu de la page produits
    IW-->>C: Affichage des produits
    
    Note over C,BD: Ajout au Panier
    C->>IW: Cliquer sur "Ajouter au panier"
    IW->>VD: add_to_cart(request, product_id)
    VD->>MP: Product.objects.get(id=product_id)
    MP->>BD: SELECT * FROM store_product WHERE id=?
    BD-->>MP: Produit trouvé
    VD->>MC: Cart.get_active_cart(user)
    MC->>BD: SELECT/INSERT dans store_cart
    BD-->>MC: Panier créé/récupéré
    VD->>MC: CartItem.objects.get_or_create()
    MC->>BD: INSERT/UPDATE dans store_cartitem
    BD-->>MC: Article ajouté
    VD-->>IW: Message de succès
    IW-->>C: Confirmation d'ajout
    
    Note over C,BD: Consultation du Panier
    C->>IW: Voir le panier
    IW->>VD: cart_detail(request)
    VD->>MC: Cart.objects.get(user=user, checked_out=False)
    MC->>BD: SELECT * FROM store_cart WHERE user=? AND checked_out=False
    BD-->>MC: Panier actif
    VD->>MC: cart.items.all()
    MC->>BD: SELECT * FROM store_cartitem WHERE cart=?
    BD-->>MC: Articles du panier
    VD-->>IW: Rendu de la page panier
    IW-->>C: Affichage du panier
    
    Note over C,BD: Passage de Commande
    C->>IW: Cliquer sur "Passer la commande"
    IW->>VD: checkout(request)
    VD->>MC: Cart.objects.get(user=user, checked_out=False)
    MC->>BD: SELECT * FROM store_cart WHERE user=? AND checked_out=False
    BD-->>MC: Panier actif
    VD->>MO: Order.objects.create()
    MO->>BD: INSERT INTO store_order
    BD-->>MO: Commande créée
    VD->>MOI: OrderItem.objects.create() pour chaque article
    MOI->>BD: INSERT INTO store_orderitem
    BD-->>MOI: Articles de commande créés
    VD->>MO: order.total = total
    MO->>BD: UPDATE store_order SET total=?
    BD-->>MO: Total mis à jour
    VD->>MC: cart.checked_out = True
    MC->>BD: UPDATE store_cart SET checked_out=True
    BD-->>MC: Panier marqué comme finalisé
    VD-->>IW: Redirection vers liste des commandes
    IW-->>C: Confirmation de commande
    
    Note over C,BD: Suivi des Commandes
    C->>IW: Voir l'historique des commandes
    IW->>VD: order_list(request)
    VD->>MO: Order.objects.filter(user=user)
    MO->>BD: SELECT * FROM store_order WHERE user=?
    BD-->>MO: Commandes de l'utilisateur
    VD-->>IW: Rendu de la liste des commandes
    IW-->>C: Affichage de l'historique
```

## Comment utiliser :

1. Allez sur [Mermaid Live Editor](https://mermaid.live/)
2. Copiez le code entre les balises ```mermaid et ```
3. Collez-le dans l'éditeur
4. Le diagramme sera généré automatiquement 