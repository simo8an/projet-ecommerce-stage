class AICursor {
  constructor() {
    this.cursor = document.createElement('div');
    this.cursor.className = 'ai-cursor';
    document.body.appendChild(this.cursor);
    this.isProduct = false;
    this.initEvents();
  }

  initEvents() {
    // Product hover effects
    document.querySelectorAll('.product-card').forEach(product => {
      product.addEventListener('mouseenter', (e) => this.onProductHover(e, product));
      product.addEventListener('mouseleave', (e) => this.onProductLeave(e, product));
      product.querySelector('.btn-view')?.addEventListener('click', (e) => {
        e.preventDefault();
        this.showQuickView(product);
      });
    });
    // Mouse movement
    document.addEventListener('mousemove', this.followCursor.bind(this));
    // Hide on mobile
    if (window.innerWidth < 768) this.cursor.style.display = 'none';
  }

  followCursor(e) {
    this.cursor.style.left = e.clientX + 'px';
    this.cursor.style.top = e.clientY + 'px';
  }

  onProductHover(e, product) {
    this.cursor.classList.add('product-hover');
    // If hovering "Voir produit" button, show magnifier
    if (e.target.classList.contains('btn-view')) {
      this.cursor.classList.add('magnifier');
    }
    // Price tag animation
    const price = product.querySelector('.product-price');
    if (price) price.classList.add('price-animate');
  }

  onProductLeave(e, product) {
    this.cursor.classList.remove('product-hover', 'magnifier');
    const price = product.querySelector('.product-price');
    if (price) price.classList.remove('price-animate');
  }

  showQuickView(product) {
    // Pulse effect
    this.cursor.classList.add('pulse');
    setTimeout(() => this.cursor.classList.remove('pulse'), 300);
    // Modal logic
    let modal = document.getElementById('quickViewModal');
    if (!modal) {
      modal = document.createElement('div');
      modal.id = 'quickViewModal';
      modal.className = 'quick-view-modal';
      document.body.appendChild(modal);
    }
    const img = product.querySelector('img').src;
    const title = product.querySelector('h3').innerText;
    const price = product.querySelector('.product-price').innerText;
    modal.innerHTML = `
      <div class="modal-content">
        <button class="close-modal">&times;</button>
        <img src="${img}" alt="${title}" />
        <h3>${title}</h3>
        <div class="modal-price">${price}</div>
        <button class="modal-add">Ajouter au panier</button>
      </div>
    `;
    modal.style.display = 'flex';
    modal.querySelector('.close-modal').onclick = () => modal.style.display = 'none';
    modal.querySelector('.modal-add').onclick = () => {
      // Optionally trigger add to cart logic
      modal.style.display = 'none';
    };
  }
}

document.addEventListener('DOMContentLoaded', () => new AICursor()); 