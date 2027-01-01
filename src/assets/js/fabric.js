/* Kognis AI Fabric: pauses the loop animation off screen and on request.
   The animation itself is CSS, so the picture still works without this file. */
(function () {
  "use strict";
  document.querySelectorAll("[data-fabric]").forEach(function (box) {
    var button = box.querySelector(".fabric__pause");
    button.hidden = false;
    button.addEventListener("click", function () {
      var paused = box.classList.toggle("is-paused");
      button.textContent = paused ? "Play animation" : "Pause animation";
    });
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (seen) {
        box.classList.toggle("is-away", !seen[0].isIntersecting);
      }).observe(box);
    }
  });
})();
