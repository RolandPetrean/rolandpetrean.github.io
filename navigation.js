document.addEventListener("keydown", (event) => {
  if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
  if (event.defaultPrevented || event.repeat || event.isComposing ||
      event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
  if (event.target.isContentEditable || event.target.matches?.("input, textarea, select")) return;

  const direction = event.key === "ArrowLeft" ? "prev" : "next";
  document.querySelector(`nav a[rel="${direction}"]`)?.click();
});
