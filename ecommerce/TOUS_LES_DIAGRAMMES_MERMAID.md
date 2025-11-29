# 🎯 TOUS LES DIAGRAMMES MERMAID - Projet E-commerce Django

## 📋 Instructions d'Utilisation

1. **Allez sur** [Mermaid Live Editor](https://mermaid.live/)
2. **Copiez** le code Mermaid que vous voulez utiliser
3. **Collez-le** dans l'éditeur de gauche
4. **Le diagramme** sera automatiquement généré à droite
5. **Exportez** en PNG, SVG ou PDF si nécessaire

---

## 🏗️ 1. DIAGRAMME DE CLASSE

```mermaid
classDiagram
    class User {
        +username: String
        +email: String
        +first_name: String
        +last_name: String
        +is_active: Boolean
        +date_joined: DateTime
        +save()
        +delete()
    }
    
    class Category {
        +name: String
        +slug: String
        +__str__()
    }
    
    class Product {
        +name: String
        +category: ForeignKey
        +price: Decimal
        +description: Text
        +image: ImageField
        +stock: PositiveInteger
        +available: Boolean
        +slug: String
        +__str__()
    }
    
    class Cart {
        +user: ForeignKey
        +created_at: DateTime
        +updated_at: DateTime
        +checked_out: Boolean
        +__str__()
        +get_active_cart(user)
    }
    
    class CartItem {
        +cart: ForeignKey
        +product: ForeignKey
        +quantity: PositiveInteger
        +subtotal: Decimal
        +__str__()
    }
    
    class Order {
        +user: ForeignKey
        +created_at: DateTime
        +status: CharField
        +total: Decimal
        +card_number_last4: CharField
        +card_brand: CharField
        +payment_method: CharField
        +first_name: CharField
        +last_name: CharField
        +email: EmailField
        +phone_number: CharField
        +address: CharField
        +city: CharField
        +state: CharField
        +zip_code: CharField
        +country: CharField
        +delivery_instructions: TextField
        +is_ready_for_delivery: Boolean
        +delivery_status_display: String
        +__str__()
    }
    
    class OrderItem {
        +order: ForeignKey
        +product: ForeignKey
        +quantity: PositiveInteger
        +price: Decimal
        +subtotal: Decimal
        +__str__()
    }
    
    class DeliveryInfo {
        +user: ForeignKey
        +nom: CharField
        +prenom: CharField
        +adresse: CharField
        +ville: CharField
        +code_postal: CharField
        +pays: CharField
        +telephone: CharField
        +date_created: DateTime
        +__str__()
    }
    
    User ||--o{ Cart : "possède"
    User ||--o{ Order : "passe"
    User ||--o{ DeliveryInfo : "a"
    Category ||--o{ Product : "contient"
    Cart ||--o{ CartItem : "contient"
    Product ||--o{ CartItem : "est dans"
    Order ||--o{ OrderItem : "contient"
    Product ||--o{ OrderItem : "est commandé"
```

---

## 👥 2. DIAGRAMME DE CAS D'UTILISATION

```mermaid
graph TB
    subgraph "Système E-commerce"
        UC1[Consulter les produits]
        UC2[Rechercher des produits]
        UC3[Voir les détails d'un produit]
        UC4[Parcourir par catégorie]
        UC5[S'inscrire]
        UC6[Se connecter]
        UC7[Se déconnecter]
        UC8[Ajouter au panier]
        UC9[Voir le panier]
        UC10[Modifier le panier]
        UC11[Vider le panier]
        UC12[Passer une commande]
        UC13[Saisir les informations de paiement]
        UC14[Saisir les informations de livraison]
        UC15[Confirmer la commande]
        UC16[Voir l'historique des commandes]
        UC17[Suivre le statut de livraison]
        UC18[Contacter le support]
        UC19[Gérer les produits]
        UC20[Gérer les catégories]
        UC21[Gérer les commandes]
        UC22[Gérer les utilisateurs]
    end
    
    subgraph "Acteurs"
        V[Visiteur]
        C[Client]
        CC[Client Connecté]
        A[Administrateur]
    end
    
    %% Relations pour les visiteurs
    V --> UC1
    V --> UC2
    V --> UC3
    V --> UC4
    V --> UC5
    V --> UC6
    
    %% Relations pour les clients
    C --> UC1
    C --> UC2
    C --> UC3
    C --> UC4
    C --> UC6
    C --> UC7
    
    %% Relations pour les clients connectés
    CC --> UC1
    CC --> UC2
    CC --> UC3
    CC --> UC4
    CC --> UC7
    CC --> UC8
    CC --> UC9
    CC --> UC10
    CC --> UC11
    CC --> UC12
    CC --> UC13
    CC --> UC14
    CC --> UC15
    CC --> UC16
    CC --> UC17
    CC --> UC18
    
    %% Relations pour l'administrateur
    A --> UC1
    A --> UC2
    A --> UC3
    A --> UC4
    A --> UC19
    A --> UC20
    A --> UC21
    A --> UC22
    
    %% Relations d'inclusion et d'extension
    UC12 -.->|include| UC13
    UC12 -.->|include| UC14
    UC12 -.->|include| UC15
    UC8 -.->|extend| UC9
    UC10 -.->|extend| UC9
    UC11 -.->|extend| UC9
```

---

## 🔄 3. DIAGRAMME DE SÉQUENCE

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

---

## 🎯 Résumé des Diagrammes

- **Diagramme de Classe** : Structure des modèles Django et leurs relations
- **Cas d'Utilisation** : Fonctionnalités du système et acteurs
- **Diagramme de Séquence** : Processus d'achat étape par étape

## 🚀 Mermaid Live Editor

**Lien direct :** [https://mermaid.live/](https://mermaid.live/)

Copiez n'importe quel code ci-dessus et collez-le dans l'éditeur pour générer vos diagrammes ! 