// Keep the figure and paper links usable without JavaScript or native dialogs.
if (window.HTMLDialogElement) {
  const viewer = document.createElement("dialog");
  viewer.className = "figure-viewer";
  viewer.innerHTML = '<div class="figure-content"></div><div class="figure-caption"><p></p><a target="_blank" rel="noopener">Full size ↗</a><button type="button" aria-label="Close figure">×</button></div>';
  document.body.append(viewer);

  document.querySelectorAll(".paper-figure").forEach((link) => {
    link.setAttribute("aria-haspopup", "dialog");
    link.addEventListener("click", (event) => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      const content = viewer.querySelector(".figure-content");
      content.replaceChildren(...Array.from(link.children, child => child.cloneNode(true)));
      const fullSize = viewer.querySelector(".figure-caption a");
      fullSize.hidden = link.querySelectorAll("img").length !== 1;
      if (!fullSize.hidden) fullSize.href = link.href;
      const caption = link.getAttribute("aria-label").replace(/^Enlarge /, "");
      viewer.setAttribute("aria-label", caption);
      viewer.querySelector("p").textContent = caption;
      viewer.showModal();
    });
  });
  viewer.addEventListener("click", (event) => {
    if (event.target === viewer || event.target.matches("button")) viewer.close();
  });
}
