// Turns clicks on [data-track] into platzky:track events. Contract: docs/plugins/capabilities.rst
document.addEventListener("click", function (e) {
  // e.target can be document itself (synthetic click), which has no closest().
  const el = e.target.closest?.("[data-track]");
  if (!el?.dataset.track) return;
  const props = {};
  // Ancestors add their props too; walking outwards, so the value nearest the click stays.
  for (let node = el; node; node = node.parentElement) {
    Object.keys(node.dataset).forEach(function (k) {
      // "trackSource" came from data-track-source; "trackingId" (data-tracking-id) is not a prop.
      if (/^track[A-Z]/.test(k)) {
        props[k.charAt(5).toLowerCase() + k.slice(6)] ??= node.dataset[k];
      }
    });
  }
  document.dispatchEvent(
    new CustomEvent("platzky:track", { detail: { name: el.dataset.track, props: props } })
  );
}, true);
