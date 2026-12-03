// Accessibility fix (WCAG 2.1.1, axe "scrollable-region-focusable"): the theme wraps wide tables in a scrolling
// container at run time. Make each one a focusable, labelled region so keyboard users can scroll it with arrow keys.
(function () {
  function fix() {
    document.querySelectorAll(".md-typeset__scrollwrap:not([tabindex])").forEach(function (el) {
      el.setAttribute("tabindex", "0");
      el.setAttribute("role", "region");
      el.setAttribute("aria-label", "Table (scrolls sideways)");
    });
  }
  new MutationObserver(fix).observe(document.documentElement, { childList: true, subtree: true });
  document.addEventListener("DOMContentLoaded", fix);
  fix();
})();
