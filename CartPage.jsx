import React from 'react';
import { useCart } from './CartContext';

export default function CartPage() {
  const { cart, updateQuantity, removeFromCart, clearCart, total } = useCart();

  return (
    <div className="min-h-screen bg-gray-50 flex flex-col items-center py-10 px-4">
      <div className="w-full max-w-3xl bg-white rounded-xl shadow-lg p-8 mb-10">
        <h1 className="text-3xl font-bold text-blue-900 mb-6 text-center">Mon Panier</h1>
        {cart.length === 0 ? (
          <p className="text-center text-gray-600">Votre panier est vide.</p>
        ) : (
          <>
            <table className="w-full mb-6">
              <thead>
                <tr className="text-left border-b">
                  <th className="py-2">Produit</th>
                  <th className="py-2">Prix</th>
                  <th className="py-2">Quantité</th>
                  <th className="py-2">Total</th>
                  <th></th>
                </tr>
              </thead>
              <tbody>
                {cart.map((item) => (
                  <tr key={item.id} className="border-b">
                    <td className="py-2 flex items-center gap-2">
                      <img src={item.image} alt={item.title} className="w-16 h-12 object-cover rounded border" />
                      <span className="font-semibold text-blue-900">{item.title}</span>
                    </td>
                    <td className="py-2">{item.price}</td>
                    <td className="py-2">
                      <input
                        type="number"
                        min="1"
                        value={item.quantity}
                        onChange={e => updateQuantity(item.id, parseInt(e.target.value) || 1)}
                        className="w-16 border rounded px-2 py-1 text-center"
                      />
                    </td>
                    <td className="py-2 font-semibold">
                      {(item.quantity * parseFloat(item.price.replace(/[^\d.]/g, ''))).toFixed(2)} dh
                    </td>
                    <td className="py-2">
                      <button
                        onClick={() => removeFromCart(item.id)}
                        className="text-red-600 hover:underline font-semibold"
                      >
                        Supprimer
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
            <div className="flex justify-between items-center mb-4">
              <button
                onClick={clearCart}
                className="bg-gray-200 text-gray-700 px-4 py-2 rounded hover:bg-gray-300 font-semibold"
              >
                Vider le panier
              </button>
              <div className="text-xl font-bold text-blue-900">
                Total: {total.toFixed(2)} dh
              </div>
            </div>
          </>
        )}
      </div>
    </div>
  );
} 