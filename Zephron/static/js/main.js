// =============================================
// ZEPHRON INTERACTIVE ENHANCEMENTS
// Making the interface feel alive like Wix
// =============================================

document.addEventListener('DOMContentLoaded', () => {

  // ====== SCROLL REVEAL ANIMATIONS ======
  const fadeInElements = document.querySelectorAll('.fade-in-up');

  if (fadeInElements.length > 0) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('revealed');
          // Optionally unobserve after revealing
          // observer.unobserve(entry.target);
        }
      });
    }, {
      threshold: 0.1,
      rootMargin: '0px 0px 50px 0px'
    });

    fadeInElements.forEach(element => {
      observer.observe(element);
    });

    // Fallback: Force reveal after a short delay to ensure content is visible
    setTimeout(() => {
      fadeInElements.forEach(el => el.classList.add('revealed'));
    }, 100);
  }

  // ====== SMOOTH SCROLL PROGRESS BAR ======
  const scrollProgress = document.createElement('div');
  scrollProgress.className = 'scroll-progress';
  document.body.appendChild(scrollProgress);

  window.addEventListener('scroll', () => {
    const windowHeight = document.documentElement.scrollHeight - document.documentElement.clientHeight;
    const scrolled = (window.scrollY / windowHeight) * 100;
    scrollProgress.style.width = scrolled + '%';
  });

  // ====== STICKY HEADER ENHANCEMENT ======
  const header = document.querySelector('header');
  if (header) {
    let lastScroll = 0;

    window.addEventListener('scroll', () => {
      const currentScroll = window.pageYOffset;

      if (currentScroll > 50) {
        header.classList.add('scrolled', 'shadow-lg');
      } else {
        header.classList.remove('scrolled', 'shadow-lg');
      }

      lastScroll = currentScroll;
    });
  }

  // ====== PARALLAX EFFECT FOR HERO SECTIONS ======
  const parallaxSections = document.querySelectorAll('.parallax-section');

  if (parallaxSections.length > 0) {
    window.addEventListener('scroll', () => {
      parallaxSections.forEach(section => {
        const scrolled = window.pageYOffset;
        const rate = scrolled * 0.5;
        section.style.transform = `translate3d(0, ${rate}px, 0)`;
      });
    });
  }

  // ====== BUTTON RIPPLE EFFECT ======
  const rippleButtons = document.querySelectorAll('.ripple');

  rippleButtons.forEach(button => {
    button.addEventListener('click', function (e) {
      const rect = this.getBoundingClientRect();
      const ripple = document.createElement('span');
      const size = Math.max(rect.width, rect.height);
      const x = e.clientX - rect.left - size / 2;
      const y = e.clientY - rect.top - size / 2;

      ripple.style.width = ripple.style.height = size + 'px';
      ripple.style.left = x + 'px';
      ripple.style.top = y + 'px';
      ripple.classList.add('ripple-effect');

      this.appendChild(ripple);

      setTimeout(() => ripple.remove(), 600);
    });
  });

  // ====== SMOOTH HOVER EFFECTS ON CARDS ======
  const productCards = document.querySelectorAll('.product-grid-item');

  productCards.forEach(card => {
    card.addEventListener('mouseenter', function () {
      this.style.transition = 'all 0.4s cubic-bezier(0.4, 0, 0.2, 1)';
    });
  });

  // ====== ANIMATE BADGES ON LOAD ======
  const badges = document.querySelectorAll('[id$="-badge"], [id$="-count"]');
  badges.forEach(badge => {
    if (!badge.classList.contains('hidden')) {
      badge.classList.add('badge-animate');
    }
  });

  // ====== SMOOTH IMAGE LOADING ======
  const images = document.querySelectorAll('img');
  images.forEach(img => {
    if (!img.complete) {
      img.style.opacity = '0';
      img.addEventListener('load', function () {
        this.style.transition = 'opacity 0.5s ease';
        this.style.opacity = '1';
      });
    }
  });

  // ====== INTERACTIVE NAVIGATION LINKS ======
  const navLinks = document.querySelectorAll('a[href^="/"], a[href^="' + window.location.origin + '"]');
  navLinks.forEach(link => {
    // Skip if it's a button or has specific classes
    if (!link.classList.contains('add-to-cart-btn') && !link.classList.contains('wishlist-btn')) {
      link.classList.add('nav-link');
    }
  });

  // ====== ENHANCED FORM FOCUS STATES ======
  const inputs = document.querySelectorAll('input, select, textarea');
  inputs.forEach(input => {
    input.addEventListener('focus', function () {
      this.style.transform = 'scale(1.01)';
      this.style.transition = 'all 0.3s ease';
    });

    input.addEventListener('blur', function () {
      this.style.transform = 'scale(1)';
    });
  });

  // ====== ICON HOVER ANIMATIONS ======
  const icons = document.querySelectorAll('svg');
  icons.forEach(icon => {
    const parent = icon.closest('a, button');
    if (parent && !parent.classList.contains('no-icon-animation')) {
      icon.classList.add('icon-hover');
    }
  });

  // ====== INTERSECTION OBSERVER FOR LAZY ELEMENTS ======
  const lazyElements = document.querySelectorAll('[data-lazy]');

  if (lazyElements.length > 0) {
    const lazyObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-loaded');
          lazyObserver.unobserve(entry.target);
        }
      });
    });

    lazyElements.forEach(el => lazyObserver.observe(el));
  }

  // ====== SMOOTH TRANSITIONS ON PAGE LOAD ======
  const mainContent = document.querySelector('main');
  if (mainContent) {
    mainContent.classList.add('page-transition');
  }

  // ====== ANIMATE NUMBERS (COUNT UP) ======
  const animateValue = (element, start, end, duration) => {
    let startTimestamp = null;
    const step = (timestamp) => {
      if (!startTimestamp) startTimestamp = timestamp;
      const progress = Math.min((timestamp - startTimestamp) / duration, 1);
      element.textContent = Math.floor(progress * (end - start) + start);
      if (progress < 1) {
        window.requestAnimationFrame(step);
      }
    };
    window.requestAnimationFrame(step);
  };

  const countElements = document.querySelectorAll('[data-count]');
  if (countElements.length > 0) {
    const countObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const target = parseInt(entry.target.getAttribute('data-count'));
          animateValue(entry.target, 0, target, 2000);
          countObserver.unobserve(entry.target);
        }
      });
    });

    countElements.forEach(el => countObserver.observe(el));
  }

  // ====== ENHANCED BUTTON INTERACTIONS ======
  const buttons = document.querySelectorAll('button:not(.no-animation), .btn, [role="button"]');
  buttons.forEach(button => {
    button.addEventListener('mousedown', function () {
      this.style.transform = 'scale(0.95)';
    });

    button.addEventListener('mouseup', function () {
      this.style.transform = 'scale(1)';
    });

    button.addEventListener('mouseleave', function () {
      this.style.transform = 'scale(1)';
    });
  });

  // ====== SMOOTH SCROLL TO ANCHOR ======
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
      const href = this.getAttribute('href');
      if (href !== '#' && href.length > 1) {
        const target = document.querySelector(href);
        if (target) {
          e.preventDefault();
          target.scrollIntoView({
            behavior: 'smooth',
            block: 'start'
          });
        }
      }
    });
  });

  // ====== MOBILE MENU ENHANCEMENT ======
  const menuButton = document.getElementById('menu-button');
  const mobileMenu = document.getElementById('mobile-menu');

  if (menuButton && mobileMenu) {
    menuButton.addEventListener('click', () => {
      mobileMenu.classList.toggle('hidden');
      mobileMenu.classList.add('slide-in-right');
    });
  }

  // ====== CURSOR TRAIL EFFECT (OPTIONAL - SUBTLE) ======
  // Uncomment if you want a subtle cursor effect
  /*
  const createCursorTrail = () => {
    const trail = document.createElement('div');
    trail.className = 'cursor-trail';
    document.body.appendChild(trail);
    
    document.addEventListener('mousemove', (e) => {
      const newTrail = trail.cloneNode();
      newTrail.style.left = e.pageX + 'px';
      newTrail.style.top = e.pageY + 'px';
      document.body.appendChild(newTrail);
      setTimeout(() => newTrail.remove(), 500);
    });
  };
  // createCursorTrail(); // Uncomment to enable
  */

  // ====== LOG INITIALIZATION ======
  console.log('✨ Zephron Interactive Enhancements Loaded');
  console.log('📊 Scroll animations active');
  console.log('🎨 Micro-interactions enabled');
});

// ====== WINDOW RESIZE HANDLER ======
let resizeTimer;
window.addEventListener('resize', () => {
  clearTimeout(resizeTimer);
  resizeTimer = setTimeout(() => {
    console.log('🔄 Layout adjusted for new viewport');
  }, 250);
});

// ====== PAGE VISIBILITY HANDLER ======
document.addEventListener('visibilitychange', () => {
  if (document.hidden) {
    // Pause animations when tab is not visible
    console.log('⏸️ Page hidden - optimizing performance');
  } else {
    console.log('▶️ Page visible - resuming animations');
  }
});
