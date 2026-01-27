// Mobile Menu
const hamburgerBtn = document.getElementById('hamburgerBtn');
const mobileMenu = document.getElementById('mobileMenu');
const closeBtn = document.getElementById('closeBtn');
const mobileOverlay = document.getElementById('mobileOverlay');
const mobileMenuLinks = document.querySelectorAll('.mobile-menu-link');

// Open menu
hamburgerBtn.addEventListener('click', function() {
    mobileMenu.classList.add('active');
    mobileOverlay.classList.add('active');
    hamburgerBtn.classList.add('active');
    document.body.style.overflow = 'hidden';
    // Disable button interactions when menu is open (except close button)
    document.querySelectorAll('button:not(.mobile-menu-close), a:not(.mobile-menu a):not(.mobile-menu-close)').forEach(el => {
        el.style.pointerEvents = 'none';
    });
});

// Close menu
function closeMenu() {
    mobileMenu.classList.remove('active');
    mobileOverlay.classList.remove('active');
    hamburgerBtn.classList.remove('active');
    document.body.style.overflow = 'auto';
    // Re-enable button interactions when menu closes
    document.querySelectorAll('button:not(.mobile-menu-close), a:not(.mobile-menu a):not(.mobile-menu-close)').forEach(el => {
        el.style.pointerEvents = 'auto';
    });
}

closeBtn.addEventListener('click', closeMenu);
mobileOverlay.addEventListener('click', closeMenu);

// Close menu on link click
mobileMenuLinks.forEach(link => {
    link.addEventListener('click', function() {
        closeMenu();
    });
});

// Close menu when clicking outside (on the page content)
document.addEventListener('click', function(event) {
    // Перевіряємо, чи клік не на меню, не на hamburger, і меню активне
    if (!mobileMenu.contains(event.target) && !hamburgerBtn.contains(event.target) && mobileMenu.classList.contains('active')) {
        closeMenu();
    }
});

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        const href = this.getAttribute('href');
        if (href !== '#' && document.querySelector(href)) {
            e.preventDefault();
            document.querySelector(href).scrollIntoView({ behavior: 'smooth' });
        }
    });
});

// Scroll indicator - smooth scroll down
const scrollIndicator = document.querySelector('.scroll-indicator');
if (scrollIndicator) {
    scrollIndicator.addEventListener('click', function(e) {
        e.preventDefault();
        const aboutSection = document.querySelector('#about');
        if (aboutSection) {
            aboutSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    });
}

// Scroll indicator fade on scroll
window.addEventListener('scroll', function() {
    const indicator = document.querySelector('.scroll-indicator');
    if (indicator) {
        if (window.scrollY > 100) {
            indicator.classList.add('hidden');
        } else {
            indicator.classList.remove('hidden');
        }
    }
});

