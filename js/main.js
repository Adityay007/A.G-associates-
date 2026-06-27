document.addEventListener('DOMContentLoaded', () => {
    // 0. BCI Disclaimer Modal
    const modal = document.getElementById('bci-disclaimer-modal');
    const agreeBtn = document.getElementById('btn-agree');
    const body = document.body;

    if (modal && agreeBtn) {
        // Check if user already agreed in this session
        if (!sessionStorage.getItem('bci_agreed')) {
            modal.classList.remove('hidden');
            body.classList.add('modal-active'); // Prevent scrolling
        } else {
            modal.classList.add('hidden');
            body.classList.remove('modal-active');
        }

        agreeBtn.addEventListener('click', () => {
            sessionStorage.setItem('bci_agreed', 'true');
            modal.classList.add('hidden');
            body.classList.remove('modal-active'); // Restore scrolling
        });
    }

    // 1. Loading Animation
    const loader = document.getElementById('loader');
    if (loader) {
        setTimeout(() => {
            loader.style.opacity = '0';
            setTimeout(() => {
                loader.style.display = 'none';
            }, 500);
        }, 800); // Small delay to let initial animations run and ensure a smooth feel
    }

    // 2. Mobile Menu Toggle
    const menuToggle = document.querySelector('.mobile-menu-toggle');
    const navLinks = document.querySelector('.nav-links');

    if (menuToggle && navLinks) {
        menuToggle.addEventListener('click', () => {
            navLinks.classList.toggle('show');
            // Change icon
            if (navLinks.classList.contains('show')) {
                menuToggle.innerHTML = '&times;';
            } else {
                menuToggle.innerHTML = '&#9776;';
            }
        });
    }

    // 3. Sticky Header
    const header = document.querySelector('.site-header');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            header.classList.add('scrolled');
        } else {
            header.classList.remove('scrolled');
        }
    });

});
