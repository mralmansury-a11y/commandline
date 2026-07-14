(function () {
  "use strict";

  const burger = document.getElementById("burgerBtn");
  const mobileMenu = document.getElementById("mobileMenu");
  if (burger && mobileMenu) {
    burger.addEventListener("click", () => {
      mobileMenu.classList.toggle("open");
    });
  }

  const flashStack = document.getElementById("flashStack");
  if (flashStack) {
    [...flashStack.children].forEach((flash) => {
      setTimeout(() => {
        flash.style.transition = "opacity .3s ease";
        flash.style.opacity = "0";
        setTimeout(() => flash.remove(), 300);
      }, 5000);
    });
  }
})();
