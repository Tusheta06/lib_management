/* Library Management System — Interactivity & UI Enhancements */

document.addEventListener('DOMContentLoaded', () => {
  // 1. Mobile Menu Toggle
  const mobileToggle = document.getElementById('mobileToggle');
  const navMenu = document.getElementById('navMenu');

  if (mobileToggle && navMenu) {
    mobileToggle.addEventListener('click', () => {
      navMenu.classList.toggle('open');
    });
  }

  // 2. Alert Auto-Dismiss & Manual Close
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(alert => {
    // Manual Close Button
    const closeBtn = alert.querySelector('.alert-close');
    if (closeBtn) {
      closeBtn.addEventListener('click', () => {
        alert.style.opacity = '0';
        setTimeout(() => alert.remove(), 250);
      });
    }

    // Auto dismiss success alerts after 5 seconds
    if (alert.classList.contains('alert-success')) {
      setTimeout(() => {
        if (alert && alert.parentNode) {
          alert.style.opacity = '0';
          setTimeout(() => alert.remove(), 250);
        }
      }, 5000);
    }
  });

  // 3. Confirmation Dialogs for Actions (Delete / Return)
  const confirmActions = document.querySelectorAll('[data-confirm]');
  confirmActions.forEach(element => {
    element.addEventListener('click', (e) => {
      const message = element.getAttribute('data-confirm') || 'Are you sure you want to perform this action?';
      if (!confirm(message)) {
        e.preventDefault();
      }
    });
  });

  // 4. Live Search Filter Auto-Submit
  const filterSelects = document.querySelectorAll('.filter-auto-submit');
  filterSelects.forEach(select => {
    select.addEventListener('change', () => {
      const form = select.closest('form');
      if (form) {
        form.submit();
      }
    });
  });

  // 5. Password Visibility Toggle (if input present)
  const togglePassBtns = document.querySelectorAll('.toggle-password');
  togglePassBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const targetId = btn.getAttribute('data-target');
      const input = document.getElementById(targetId);
      if (input) {
        const type = input.getAttribute('type') === 'password' ? 'text' : 'password';
        input.setAttribute('type', type);
        btn.textContent = type === 'password' ? 'Show' : 'Hide';
      }
    });
  });
});
