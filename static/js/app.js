document.addEventListener("DOMContentLoaded", () => {
  const form = document.querySelector('form[enctype="multipart/form-data"]');
  if (form) form.addEventListener("submit", () => {
    const button = form.querySelector('button[type="submit"], button:not([type])');
    if (button) { button.disabled = true; button.textContent = "Processing…"; }
  });
});
