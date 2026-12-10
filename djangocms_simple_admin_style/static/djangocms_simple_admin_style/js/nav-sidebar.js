// nav-sidebar.js
// Opens a long navigation sidebar scrolled to the current model.
//
// The stylesheet asks for this with `scroll-initial-target`, which needs no
// script. This is the fallback for browsers without that property; where it
// is supported the script does nothing.
"use strict";
{
  const sidebar = document.getElementById("nav-sidebar");

  const scrollToCurrentModel = () => {
    const current = sidebar.querySelector(".current-model");
    if (!current) {
      return;
    }
    const box = sidebar.getBoundingClientRect();
    const row = current.getBoundingClientRect();
    // A closed sidebar has no box; there is nothing to scroll yet.
    if (!box.height || (row.top >= box.top && row.bottom <= box.bottom)) {
      return;
    }
    // Set scrollTop rather than call scrollIntoView(), which would scroll the
    // page as well as the sidebar.
    sidebar.scrollTop += row.top - box.top - (box.height - row.height) / 2;
  };

  if (sidebar && !CSS.supports("scroll-initial-target", "nearest")) {
    scrollToCurrentModel();
    // A sidebar that was closed on load is laid out when it is opened.
    const toggle = document.getElementById("toggle-nav-sidebar");
    if (toggle) {
      toggle.addEventListener("click", scrollToCurrentModel);
    }
  }
}
