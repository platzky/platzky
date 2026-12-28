// Turns clicks on [data-track] into platzky:track events. Contract: docs/plugins/capabilities.rst
document.addEventListener("click", function (e) {
  // e.target can be document itself (synthetic click), which has no closest().
  var el = e.target.closest && e.target.closest("[data-track]");
  if (!el || !el.dataset.track) return;
  var props = {};
  Object.keys(el.dataset).forEach(function (k) {
    // "trackSource" came from data-track-source; "trackingId" (data-tracking-id) is not a prop.
    if (/^track[A-Z]/.test(k)) {
      props[k.charAt(5).toLowerCase() + k.slice(6)] = el.dataset[k];
    }
  });
  document.dispatchEvent(
    new CustomEvent("platzky:track", { detail: { name: el.dataset.track, props: props } })
  );
}, true);
