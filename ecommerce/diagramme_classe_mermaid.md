# Diagramme de Classe - Mermaid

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

## Comment utiliser :

1. Allez sur [Mermaid Live Editor](https://mermaid.live/)
2. Copiez le code entre les balises ```mermaid et ```
3. Collez-le dans l'éditeur
4. Le diagramme sera généré automatiquement 