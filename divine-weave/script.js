// Mobile Menu Toggle
function toggleMenu() {
    const menu = document.getElementById('mobile-menu');
    menu.classList.toggle('hidden');
}

// Simple Add to Cart Interaction
function addToCart(productName) {
    const cartCount = document.getElementById('cart-count');
    if(cartCount) {
        let current = parseInt(cartCount.innerText);
        cartCount.innerText = current + 1;
    }
    alert(productName + " added to your cart!");
}

// Filter Toggle (Mobile)
function toggleFilters() {
    const filters = document.getElementById('mobile-filters');
    if(filters) filters.classList.toggle('hidden');
}

// Image Gallery
function changeImage(src) {
    const mainImage = document.getElementById('main-image');
    if(mainImage) mainImage.src = src;
}
