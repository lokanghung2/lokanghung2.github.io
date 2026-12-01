document.addEventListener("DOMContentLoaded", () => {
  const pageKey = "aiot_guide_" + location.pathname.split("/").pop();

  // Persistent checklist
  document.querySelectorAll('.step-check input[type="checkbox"]').forEach((cb, idx) => {
    const id = cb.dataset.stepId || `${pageKey}_step_${idx}`;
    const saved = localStorage.getItem(id);
    if (saved === "1") {
      cb.checked = true;
      cb.closest(".step-block")?.classList.add("step-done");
    }
    cb.addEventListener("change", () => {
      localStorage.setItem(id, cb.checked ? "1" : "0");
      cb.closest(".step-block")?.classList.toggle("step-done", cb.checked);
    });
  });

  // Copy buttons on code blocks
  document.querySelectorAll("pre").forEach((pre) => {
    const wrap = document.createElement("div");
    wrap.className = "code-wrap";
    pre.parentNode.insertBefore(wrap, pre);
    wrap.appendChild(pre);

    const btn = document.createElement("button");
    btn.className = "copy-btn";
    btn.textContent = "複製";
    btn.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(pre.innerText);
        btn.textContent = "已複製";
        setTimeout(() => (btn.textContent = "複製"), 1500);
      } catch {
        btn.textContent = "失敗";
      }
    });
    wrap.appendChild(btn);
  });

  // Lightbox for screenshots
  const lb = document.createElement("div");
  lb.className = "lightbox";
  const lbImg = document.createElement("img");
  lb.appendChild(lbImg);
  lb.addEventListener("click", () => lb.classList.remove("open"));
  document.body.appendChild(lb);

  document.querySelectorAll(".shot-card img").forEach((img) => {
    img.addEventListener("click", () => {
      lbImg.src = img.src;
      lb.classList.add("open");
    });
  });
});
