import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import { CartProvider } from './CartContext';
import HomePage from './HomePage';
import CartPage from './CartPage';

export default function App() {
  return (
    <CartProvider>
      <Router>
        <nav className="bg-blue-900 text-white px-6 py-4 flex justify-between items-center">
          <Link to="/" className="text-2xl font-bold">start Consulting</Link>
          <Link to="/cart" className="bg-blue-700 px-4 py-2 rounded hover:bg-blue-800 font-semibold">Mon Panier</Link>
        </nav>
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/cart" element={<CartPage />} />
        </Routes>
      </Router>
    </CartProvider>
  );
} 