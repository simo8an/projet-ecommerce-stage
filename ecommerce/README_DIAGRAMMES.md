# Diagrammes UML - Projet E-commerce Django

Ce dossier contient les diagrammes UML du projet e-commerce Django au format PlantUML.

## 📊 Diagrammes Disponibles

### 1. Diagramme de Classe (`diagramme_classe.puml`)
**Description :** Représente la structure des classes et leurs relations dans le système.

**Classes principales :**
- **User** : Utilisateur Django (authentification)
- **Category** : Catégories de produits
- **Product** : Produits du catalogue
- **Cart/CartItem** : Gestion du panier d'achat
- **Order/OrderItem** : Commandes et articles commandés
- **DeliveryInfo** : Informations de livraison

**Relations :**
- Un User peut avoir plusieurs Carts, Orders et DeliveryInfo
- Une Category contient plusieurs Products
- Un Cart contient plusieurs CartItems
- Une Order contient plusieurs OrderItems

### 2. Diagramme de Cas d'Utilisation (`diagramme_cas_utilisation.puml`)
**Description :** Montre les fonctionnalités du système et les acteurs qui les utilisent.

**Acteurs :**
- **Visiteur** : Peut consulter les produits et s'inscrire
- **Client** : Peut se connecter et consulter
- **Client Connecté** : Accès complet aux fonctionnalités d'achat
- **Administrateur** : Gestion du système

**Cas d'utilisation principaux :**
- Gestion des produits et catégories
- Processus d'achat (panier → commande → livraison)
- Authentification et gestion des comptes
- Suivi des commandes

### 3. Diagramme de Séquence (`diagramme_sequence.puml`)
**Description :** Illustre le processus d'achat étape par étape.

**Séquences couvertes :**
1. Consultation des produits
2. Ajout au panier
3. Consultation du panier
4. Passage de commande
5. Suivi des commandes

## 🛠️ Comment Utiliser ces Diagrammes

### Option 1 : PlantUML Online
1. Allez sur [PlantUML Online Server](http://www.plantuml.com/plantuml/uml/)
2. Copiez le contenu d'un fichier `.puml`
3. Collez-le dans l'éditeur
4. Le diagramme sera généré automatiquement

### Option 2 : Extension VS Code
1. Installez l'extension "PlantUML" dans VS Code
2. Ouvrez un fichier `.puml`
3. Utilisez `Ctrl+Shift+P` → "PlantUML: Preview Current Diagram"

### Option 3 : Plugin IntelliJ/WebStorm
1. Installez le plugin "PlantUML integration"
2. Ouvrez un fichier `.puml`
3. Le diagramme sera affiché automatiquement

### Option 4 : Command Line
```bash
# Installer PlantUML
npm install -g plantuml

# Générer les images
plantuml diagramme_classe.puml
plantuml diagramme_cas_utilisation.puml
plantuml diagramme_sequence.puml
```

## 🚀 Lancement du Projet Django

### Prérequis
- Python 3.8+
- Django 4.0+

### Installation et Lancement
```bash
# 1. Aller dans le dossier du projet
cd ecommerce

# 2. Créer un environnement virtuel (optionnel mais recommandé)
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Appliquer les migrations
python manage.py migrate

# 5. Créer un superutilisateur (optionnel)
python manage.py createsuperuser

# 6. Lancer le serveur de développement
python manage.py runserver

# 7. Ouvrir dans le navigateur
# http://127.0.0.1:8000/
```

## 📁 Structure du Projet

```
ecommerce/
├── store/                 # Application principale e-commerce
│   ├── models.py         # Modèles de données
│   ├── views.py          # Logique métier
│   ├── urls.py           # Configuration des URLs
│   └── templates/        # Templates HTML
├── base/                  # Application de base
├── ecommerce/             # Configuration du projet
│   ├── settings.py       # Paramètres Django
│   └── urls.py           # URLs principales
├── media/                 # Fichiers uploadés (images)
├── static/                # Fichiers statiques
└── manage.py              # Script de gestion Django
```

## 🔧 Fonctionnalités Principales

- **Catalogue de produits** avec catégories
- **Système de panier** persistant
- **Processus d'achat** complet
- **Gestion des commandes** et suivi
- **Authentification utilisateur**
- **Interface d'administration** Django
- **Gestion des images** de produits

## 📝 Notes de Développement

- Le projet utilise SQLite en développement
- Les images sont stockées dans `media/products/`
- L'authentification utilise le système Django par défaut
- Le panier est géré via des modèles Django (pas de sessions)
- Les commandes incluent les informations de livraison et de paiement 