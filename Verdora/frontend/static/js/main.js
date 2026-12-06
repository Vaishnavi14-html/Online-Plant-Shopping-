/**
 * Verdora - Main JavaScript File
 * Handles animations, interactions, and dynamic features
 */

// Initialize on DOM Load
document.addEventListener('DOMContentLoaded', function() {
    // Initialize animations
    initScrollAnimations();
    initNavbar();
    initCarousel();
    
    // Auto-dismiss alerts after 5 seconds
    autoDismissAlerts();
    
    // Initialize tooltips if Bootstrap is loaded
    if (typeof bootstrap !== 'undefined') {
        initTooltips();
    }
});

/**
 * Scroll Animations
 * Adds fade-in animations to elements as they scroll into view
 */
function initScrollAnimations() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);
    
    // Observe all cards and sections
    const animatedElements = document.querySelectorAll('.product-card, .event-card, .offer-card, .goal-card, .campaign-card');
    animatedElements.forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(30px)';
        el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(el);
    });
}

/**
 * Navbar Scroll Effect
 * Changes navbar appearance on scroll
 */
function initNavbar() {
    const navbar = document.querySelector('.navbar');
    
    window.addEventListener('scroll', function() {
        if (window.scrollY > 50) {
            navbar.style.boxShadow = '0 4px 20px rgba(0,0,0,0.15)';
            navbar.style.padding = '0.5rem 0';
        } else {
            navbar.style.boxShadow = '0 2px 15px rgba(0,0,0,0.1)';
            navbar.style.padding = '1rem 0';
        }
    });
}

/**
 * Carousel Auto-play Control
 */
function initCarousel() {
    const carousels = document.querySelectorAll('.carousel');
    carousels.forEach(carousel => {
        // Pause on hover
        carousel.addEventListener('mouseenter', function() {
            const bsCarousel = bootstrap.Carousel.getInstance(carousel);
            if (bsCarousel) {
                bsCarousel.pause();
            }
        });
        
        // Resume on mouse leave
        carousel.addEventListener('mouseleave', function() {
            const bsCarousel = bootstrap.Carousel.getInstance(carousel);
            if (bsCarousel) {
                bsCarousel.cycle();
            }
        });
    });
}

/**
 * Auto-dismiss Alert Messages
 */
function autoDismissAlerts() {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
            bsAlert.close();
        }, 5000);
    });
}

/**
 * Initialize Bootstrap Tooltips
 */
function initTooltips() {
    const tooltipTriggerList = [].slice.call(
        document.querySelectorAll('[data-bs-toggle="tooltip"]')
    );
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

/**
 * Smooth Scroll to Top
 */
function scrollToTop() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}

// Show/Hide Scroll to Top Button
window.addEventListener('scroll', function() {
    const scrollTopBtn = document.getElementById('scrollTopBtn');
    if (scrollTopBtn) {
        if (window.scrollY > 300) {
            scrollTopBtn.style.display = 'block';
        } else {
            scrollTopBtn.style.display = 'none';
        }
    }
});

/**
 * Add to Cart Animation
 */
function addToCartAnimation(button) {
    const originalText = button.innerHTML;
    button.innerHTML = '<i class="fas fa-check"></i> Added!';
    button.disabled = true;
    
    setTimeout(() => {
        button.innerHTML = originalText;
        button.disabled = false;
    }, 2000);
}

/**
 * Search Functionality Enhancement
 */
const searchInput = document.querySelector('input[name="search"]');
if (searchInput) {
    searchInput.addEventListener('input', function(e) {
        // Can add live search suggestions here
        console.log('Searching for:', e.target.value);
    });
}

/**
 * Quantity Selector
 */
document.querySelectorAll('.quantity-selector input').forEach(input => {
    input.addEventListener('change', function() {
        if (this.value < 1) this.value = 1;
        if (this.max && this.value > parseInt(this.max)) {
            this.value = this.max;
        }
    });
});

/**
 * Newsletter Form Submission
 */
const newsletterForm = document.querySelector('.newsletter-form');
if (newsletterForm) {
    newsletterForm.addEventListener('submit', function(e) {
        e.preventDefault();
        const email = this.querySelector('input[type="email"]').value;
        
        // Show success message
        alert('Thank you for subscribing! Welcome to Verdora community.');
        this.reset();
    });
}

/**
 * Form Validation Enhancement
 */
const forms = document.querySelectorAll('.needs-validation');
forms.forEach(form => {
    form.addEventListener('submit', function(e) {
        if (!form.checkValidity()) {
            e.preventDefault();
            e.stopPropagation();
        }
        form.classList.add('was-validated');
    });
});

/**
 * Image Lazy Loading Fallback
 */
if ('loading' in HTMLImageElement.prototype) {
    const images = document.querySelectorAll('img[loading="lazy"]');
    images.forEach(img => {
        img.src = img.dataset.src;
    });
} else {
    // Fallback for browsers that don't support lazy loading
    const script = document.createElement('script');
    script.src = 'https://cdnjs.cloudflare.com/ajax/libs/lazysizes/5.3.2/lazysizes.min.js';
    document.body.appendChild(script);
}

/**
 * Dynamic Price Calculation
 */
function calculatePrice(basePrice, discount) {
    return (basePrice * (100 - discount) / 100).toFixed(2);
}

/**
 * Cart Item Count Update
 */
function updateCartCount() {
    // This would typically fetch from the server
    const cartIcon = document.querySelector('.nav-link[href*="cart"]');
    if (cartIcon) {
        // Add badge with count
        // Example: cartIcon.innerHTML += '<span class="badge bg-danger">3</span>';
    }
}

/**
 * Event Registration Confirmation
 */
function confirmEventRegistration(eventName) {
    return confirm(`Are you sure you want to register for "${eventName}"?`);
}

/**
 * Product Filter Toggle
 */
const filterToggles = document.querySelectorAll('[data-filter]');
filterToggles.forEach(toggle => {
    toggle.addEventListener('click', function() {
        const filterValue = this.dataset.filter;
        // Implement filtering logic here
        console.log('Filtering by:', filterValue);
    });
});

/**
 * Mobile Menu Enhancement
 */
const navbarToggler = document.querySelector('.navbar-toggler');
if (navbarToggler) {
    navbarToggler.addEventListener('click', function() {
        this.classList.toggle('active');
    });
}

/**
 * Parallax Effect for Hero Section
 */
window.addEventListener('scroll', function() {
    const heroSection = document.querySelector('.hero-section');
    if (heroSection) {
        const scrolled = window.pageYOffset;
        heroSection.style.transform = `translateY(${scrolled * 0.5}px)`;
    }
});

/**
 * Animate Numbers (for statistics)
 */
function animateValue(element, start, end, duration) {
    let startTimestamp = null;
    const step = (timestamp) => {
        if (!startTimestamp) startTimestamp = timestamp;
        const progress = Math.min((timestamp - startTimestamp) / duration, 1);
        element.innerHTML = Math.floor(progress * (end - start) + start);
        if (progress < 1) {
            window.requestAnimationFrame(step);
        }
    };
    window.requestAnimationFrame(step);
}

// Animate statistics when visible
const statsObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            const element = entry.target;
            const endValue = parseInt(element.dataset.value);
            animateValue(element, 0, endValue, 2000);
            statsObserver.unobserve(element);
        }
    });
});

document.querySelectorAll('[data-value]').forEach(el => {
    statsObserver.observe(el);
});

/**
 * Copy to Clipboard
 */
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        alert('Copied to clipboard!');
    });
}

/**
 * Print Order Details
 */
function printOrder() {
    window.print();
}

/**
 * Share on Social Media
 */
function shareOnSocial(platform, url, title) {
    let shareUrl = '';
    
    switch(platform) {
        case 'facebook':
            shareUrl = `https://www.facebook.com/sharer/sharer.php?u=${url}`;
            break;
        case 'twitter':
            shareUrl = `https://twitter.com/intent/tweet?url=${url}&text=${title}`;
            break;
        case 'whatsapp':
            shareUrl = `https://wa.me/?text=${title} ${url}`;
            break;
        case 'pinterest':
            shareUrl = `https://pinterest.com/pin/create/button/?url=${url}&description=${title}`;
            break;
    }
    
    if (shareUrl) {
        window.open(shareUrl, '_blank', 'width=600,height=400');
    }
}

/**
 * Dark Mode Toggle (if needed in future)
 */
function toggleDarkMode() {
    document.body.classList.toggle('dark-mode');
    localStorage.setItem('darkMode', document.body.classList.contains('dark-mode'));
}

// Check for saved dark mode preference
if (localStorage.getItem('darkMode') === 'true') {
    document.body.classList.add('dark-mode');
}

/**
 * Console Welcome Message
 */
console.log('%cWelcome to Verdora! 🌿', 'color: #2d6a4f; font-size: 20px; font-weight: bold;');
console.log('%cMaking the world greener, one plant at a time.', 'color: #1b9988; font-size: 14px;');
