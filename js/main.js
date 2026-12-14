/* MH BRAND Angoori Atta - Main JavaScript */

document.addEventListener('DOMContentLoaded', function () {
  // Mobile nav toggle
  const toggle = document.querySelector('.nav-toggle');
  const nav = document.querySelector('.main-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', nav.classList.contains('open'));
    });
    // Close on link click
    nav.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', () => nav.classList.remove('open'));
    });
  }

  // Active nav link
  const currentPage = window.location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.main-nav a').forEach(link => {
    const href = link.getAttribute('href');
    if (href === currentPage || (currentPage === '' && href === 'index.html')) {
      link.classList.add('active');
    }
  });

  // Form handlers (demo success messages)
  const forms = document.querySelectorAll('form[data-form]');
  forms.forEach(form => {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      const msg = form.querySelector('.form-message');
      if (msg) {
        msg.className = 'form-message success';
        msg.textContent = getSuccessMessage(form.dataset.form);
        msg.style.display = 'block';
        form.reset();
        // Optional: scroll to message
        msg.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      }
    });
  });

  // Quantity selectors
  document.querySelectorAll('.qty-select').forEach(select => {
    select.addEventListener('change', function () {
      const priceEl = this.closest('.product-card, .order-item')?.querySelector('.dynamic-price');
      if (priceEl && this.dataset.base) {
        const base = parseFloat(this.dataset.base);
        const qty = parseFloat(this.value) || 1;
        priceEl.textContent = '₹' + (base * qty).toLocaleString('en-IN');
      }
    });
  });
});

function getSuccessMessage(type) {
  const messages = {
    contact: 'Thank you! Your message has been received. We will contact you shortly on WhatsApp or phone.',
    order: 'Order request submitted successfully! Our team will confirm availability and pricing via WhatsApp within a few hours.',
    bulk: 'Bulk enquiry received! A dedicated sales representative will contact you shortly with wholesale rates.',
    sample: 'Sample request noted. We will arrange a sample delivery / collection and inform you via WhatsApp.',
    quick: 'Quick order noted. Please continue on WhatsApp for instant confirmation.'
  };
  return messages[type] || 'Thank you! We have received your request and will respond soon.';
}

// WhatsApp helper
function openWhatsApp(message) {
  const phone = '917042739754';
  const text = encodeURIComponent(message || 'Hello MH BRAND, I am interested in Angoori Atta.');
  window.open(`https://wa.me/${phone}?text=${text}`, '_blank');
}

// Click-to-call
function callNow() {
  window.location.href = 'tel:+917042739754';
}
