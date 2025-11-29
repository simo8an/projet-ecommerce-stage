import React from 'react';
import { useCart } from './CartContext';
import { useNavigate } from 'react-router-dom';

const products = [
  { id: 1, title: 'Carte SSD', price: 600, image: 'https://via.placeholder.com/150', badge: 'Promo' },
  { id: 2, title: 'Ordinateur Dell XPS 13', price: 1200, image: 'https://via.placeholder.com/150', badge: 'Nouveau' },
  { id: 3, title: 'Imprimante HP LaserJet Pro', price: 1150, image: 'https://via.placeholder.com/150', badge: '' },
  { id: 4, title: 'Clavier Logitech G512', price: 1210, image: 'https://via.placeholder.com/150', badge: 'Promo' },
  { id: 5, title: 'Écran AMOLED 6,1", 128Go', price: 10450, image: 'https://via.placeholder.com/150', badge: 'Nouveau' },
  { id: 6, title: 'HP LaserJet Pro', price: 2750, image: 'https://via.placeholder.com/150', badge: '' },
];

function formatPrice(price) {
  return price.toLocaleString('fr-FR', { minimumFractionDigits: 2 }) + ' dh';
}

export default function HomePage() {
  const { addToCart, cart } = useCart();
  const navigate = useNavigate();
  const cartCount = cart.reduce((sum, item) => sum + item.quantity, 0);

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-blue-100 relative pb-24">
      {/* Header Section */}
      <header className="w-full flex flex-col items-center justify-center py-16 px-4">
        <h1 className="text-4xl md:text-5xl font-extrabold text-blue-900 text-center mb-2 relative group">
          Bienvenue sur start Consulting
          <span className="block h-1 w-24 mx-auto mt-2 bg-gradient-to-r from-blue-500 to-blue-700 rounded-full transition-all duration-500 group-hover:w-40 group-hover:from-pink-500 group-hover:to-blue-500 animate-pulse"></span>
        </h1>
        <p className="text-lg text-center text-gray-700 mt-4">
          Découvrez nos produits high-tech au meilleur prix !
        </p>
      </header>

      {/* Products Grid */}
      <div className="max-w-6xl mx-auto px-4">
        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-8">
          {products.map((product) => (
            <div
              key={product.id}
              className="relative bg-white rounded-2xl shadow-lg p-6 flex flex-col items-center transition-transform duration-300 hover:scale-105 hover:shadow-2xl group"
            >
              {product.badge && (
                <span className="absolute top-4 left-4 bg-gradient-to-r from-pink-500 to-blue-500 text-white text-xs font-bold px-3 py-1 rounded-full shadow animate-bounce">
                  {product.badge}
                </span>
              )}
              <img
                src={product.image}
                alt={product.title}
                className="w-32 h-32 object-cover rounded mb-4 border border-gray-200 shadow-sm"
              />
              <h3 className="text-lg font-bold text-blue-900 mb-1 text-center font-sans tracking-tight">
                {product.title}
              </h3>
              <div className="text-base font-semibold text-blue-700 mb-4 text-center">
                {formatPrice(product.price)}
              </div>
              <button
                className="w-full py-2 mb-2 bg-gradient-to-r from-blue-600 to-blue-400 text-white rounded-lg font-semibold shadow hover:from-pink-500 hover:to-blue-500 transition-all duration-300 focus:outline-none focus:ring-2 focus:ring-blue-400"
                onClick={() => addToCart(product)}
              >
                Ajouter au panier
              </button>
              <button
                className="w-full py-2 bg-white border border-blue-200 text-blue-700 rounded-lg font-semibold shadow hover:bg-blue-50 transition-all duration-300"
                onClick={() => navigate(`/produit/${product.id}`)}
              >
                Voir produit
              </button>
            </div>
          ))}
        </div>
      </div>

      {/* Floating Cart Icon */}
      <button
        className="fixed bottom-8 right-8 z-50 bg-gradient-to-r from-blue-600 to-blue-400 text-white p-4 rounded-full shadow-lg hover:scale-110 transition-transform duration-300 flex items-center justify-center"
        onClick={() => navigate('/cart')}
        aria-label="Voir le panier"
      >
        {/* Heroicons Shopping Cart SVG */}
        <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" strokeWidth={1.5} stroke="currentColor" className="w-7 h-7">
          <path strokeLinecap="round" strokeLinejoin="round" d="M2.25 3h1.386c.51 0 .955.343 1.087.835l.383 1.437m0 0L6.75 9.75m-1.644-4.478h13.938c.764 0 1.334.74 1.153 1.482l-1.347 5.386a1.125 1.125 0 01-1.088.832H6.375m0 0L5.1 5.272m1.275 4.478l1.5 6m0 0a2.25 2.25 0 104.5 0m-4.5 0h4.5" />
        </svg>
        {cartCount > 0 && (
          <span className="absolute -top-2 -right-2 bg-pink-500 text-white text-xs font-bold px-2 py-0.5 rounded-full shadow animate-bounce">
            {cartCount}
          </span>
        )}
      </button>
    </div>
  );
} 