// ============================================================
// NivasSync - main.js
// JavaScript for interactive features (mobile menu, toast, etc.)
// ============================================================


// ---- 1. MOBILE HAMBURGER MENU ----
// Opens/closes the nav links on small screens

function toggleMenu() {
    var navLinks  = document.getElementById('nav-links');
    var hamburger = document.getElementById('hamburger');

    if (navLinks) {
        navLinks.classList.toggle('open');
    }
}

// Close menu when user clicks any nav link (mobile)
document.addEventListener('DOMContentLoaded', function () {

    var navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(function (link) {
        link.addEventListener('click', function () {
            var menu = document.getElementById('nav-links');
            if (menu) menu.classList.remove('open');
        });
    });


    // ---- 2. AUTO-CLOSE TOAST NOTIFICATIONS ----
    // Toasts disappear automatically after 5 seconds

    var toasts = document.querySelectorAll('.toast');
    toasts.forEach(function (toast) {
        setTimeout(function () {
            toast.style.opacity    = '0';
            toast.style.transform  = 'translateX(100%)';
            toast.style.transition = 'all 0.5s ease';
            setTimeout(function () {
                toast.remove();
            }, 500);
        }, 5000); // 5000ms = 5 seconds
    });


    // ---- 3. NAVBAR SHADOW ON SCROLL ----
    // Add shadow to navbar when user scrolls down

    window.addEventListener('scroll', function () {
        var navbar = document.getElementById('navbar');
        if (navbar) {
            if (window.scrollY > 50) {
                navbar.style.boxShadow = '0 4px 25px rgba(0,0,0,0.12)';
            } else {
                navbar.style.boxShadow = '0 2px 20px rgba(0,0,0,0.08)';
            }
        }
    });


    // ---- 4. ANIMATE NUMBERS IN STATS BAR (Home Page) ----
    // Numbers count up from 0 when they come into view

    function animateNumber(el, target) {
        var start   = 0;
        var duration = 2000; // 2 seconds
        var step    = target / (duration / 16); // 60fps approx

        var timer = setInterval(function () {
            start += step;
            if (start >= target) {
                start = target;
                clearInterval(timer);
            }
            el.textContent = Math.floor(start) + (el.dataset.suffix || '');
        }, 16);
    }

    // Use IntersectionObserver to trigger animation when stats are visible
    var statNumbers = document.querySelectorAll('.stat-item h3');
    if (statNumbers.length > 0) {
        var observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    var el     = entry.target;
                    var text   = el.textContent;
                    var target = parseInt(text.replace(/\D/g, ''));
                    if (!isNaN(target)) {
                        el.dataset.suffix = text.replace(/[0-9]/g, '');
                        animateNumber(el, target);
                        observer.unobserve(el);
                    }
                }
            });
        }, { threshold: 0.5 });

        statNumbers.forEach(function (el) {
            observer.observe(el);
        });
    }


    // ---- 5. FORM VALIDATION FOR CONTACT FORM ----

    var contactForm = document.getElementById('contactForm');
    if (contactForm) {
        contactForm.addEventListener('submit', function (e) {
            var name    = contactForm.querySelector('[name="name"]');
            var email   = contactForm.querySelector('[name="email"]');
            var subject = contactForm.querySelector('[name="subject"]');
            var message = contactForm.querySelector('[name="message"]');

            // Simple check: all required fields must not be empty
            if (!name.value.trim() || !email.value.trim() || !subject.value || !message.value.trim()) {
                e.preventDefault(); // Stop form submission
                alert('Please fill in all required fields!');
                return;
            }

            // Email format validation using a simple regex
            var emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (!emailPattern.test(email.value.trim())) {
                e.preventDefault();
                alert('Please enter a valid email address!');
            }
        });
    }


    // ---- 6. FORM VALIDATION FOR COMPLAINT FORM ----

    var complaintForm = document.getElementById('complaintForm');
    if (complaintForm) {
        complaintForm.addEventListener('submit', function (e) {
            var title       = complaintForm.querySelector('[name="title"]');
            var description = complaintForm.querySelector('[name="description"]');
            var category    = complaintForm.querySelector('[name="category"]');

            if (!title.value.trim() || !description.value.trim() || !category.value) {
                e.preventDefault();
                alert('Please fill in all required fields before submitting!');
            }
        });
    }


    // ---- 7. FEEDBACK FORM STAR RATING VALIDATION ----

    var feedbackForm = document.getElementById('feedbackForm');
    if (feedbackForm) {
        feedbackForm.addEventListener('submit', function (e) {
            var ratingSelected = feedbackForm.querySelector('input[name="rating"]:checked');
            if (!ratingSelected) {
                e.preventDefault();
                alert('Please select a star rating before submitting!');
            }
        });
    }


    // ---- 8. SMOOTH SCROLL FOR ANCHOR LINKS ----

    var anchorLinks = document.querySelectorAll('a[href^="#"]');
    anchorLinks.forEach(function (link) {
        link.addEventListener('click', function (e) {
            var target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

}); // End DOMContentLoaded
