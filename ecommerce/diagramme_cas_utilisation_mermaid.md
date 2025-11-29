# Diagramme de Cas d'Utilisation - Mermaid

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

## Comment utiliser :

1. Allez sur [Mermaid Live Editor](https://mermaid.live/)
2. Copiez le code entre les balises ```mermaid et ```
3. Collez-le dans l'éditeur
4. Le diagramme sera généré automatiquement 