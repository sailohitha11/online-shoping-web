// Auto-dismiss alert messages after 4 seconds
document.addEventListener('DOMContentLoaded', () => {
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(alert => {
    setTimeout(() => {
      alert.style.transition = 'opacity 0.5s ease, max-height 0.5s ease';
      alert.style.opacity = '0';
      alert.style.maxHeight = '0';
      alert.style.overflow = 'hidden';
      setTimeout(() => alert.remove(), 500);
    }, 4000);
  });

  // Quantity control — highlight active qty input
  document.querySelectorAll('.qty-control input[type="number"]').forEach(input => {
    input.addEventListener('change', () => {
      const val = parseInt(input.value);
      const max = parseInt(input.max) || 9999;
      if (val < 1) input.value = 1;
      if (val > max) input.value = max;
    });
  });

  // Payment option radio highlight
  document.querySelectorAll('.payment-option input[type="radio"]').forEach(radio => {
    radio.addEventListener('change', () => {
      document.querySelectorAll('.payment-option').forEach(o => o.classList.remove('active'));
      radio.closest('.payment-option').classList.add('active');
    });
  });

  // Add to cart button feedback animation
  document.querySelectorAll('[href*="cart/add"]').forEach(btn => {
    btn.addEventListener('click', function (e) {
      const orig = this.textContent;
      this.textContent = '✔ Added!';
      this.style.background = 'var(--success)';
      setTimeout(() => {
        this.textContent = orig;
        this.style.background = '';
      }, 1200);
    });
  });
});
