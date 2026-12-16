// Small progressive enhancement: collapse the mobile menu after choosing a section.
document.querySelectorAll("#navContent .nav-link").forEach((link) => {
  link.addEventListener("click", () => {
    const menu = document.getElementById("navContent");
    if (menu && menu.classList.contains("show") && window.bootstrap) {
      window.bootstrap.Collapse.getOrCreateInstance(menu).hide();
    }
  });
});
