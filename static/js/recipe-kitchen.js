(() => {
  "use strict";
  // Sharing is independent of ingredient markup, including legacy recipes.
  const share = document.querySelector("[data-recipe-share]");
  const shareStatus = document.querySelector("[data-share-status]");
  const manual = document.querySelector("[data-share-manual]");
  const shareURL = document.getElementById("recipe-share-url");
  if (share && shareStatus && manual && shareURL) {
    const data = { title: share.dataset.shareTitle, url: shareURL.value };
    let busy = false;
    const copyLink = async () => {
      try {
        await navigator.clipboard.writeText(data.url);
        shareStatus.textContent = "Recipe link copied.";
      } catch (_) {
        manual.hidden = false;
        shareStatus.textContent = "Copy this link to share the recipe.";
        shareURL.focus();
        shareURL.select();
      }
    };
    share.addEventListener("click", async () => {
      if (busy) return;
      busy = true;
      shareStatus.textContent = "";
      manual.hidden = true;
      try {
        if (typeof navigator.share === "function" &&
            (typeof navigator.canShare !== "function" || navigator.canShare(data))) {
          try {
            await navigator.share(data);
          } catch (error) {
            // Closing the OS sheet is not a request to copy the link.
            if (error?.name !== "AbortError") await copyLink();
          }
        } else {
          await copyLink();
        }
      } catch (_) {
        // Some browsers reject canShare or restrict sharing permissions.
        await copyLink();
      } finally {
        busy = false;
      }
    });
    share.hidden = false;
  }

  // Progressive enhancement of BOTH structured and legacy Markdown ingredients.
  // Method-specific quantities come only from author-supplied front matter.
  const container = document.getElementById("recipe-body");
  if (!container) return;
  const headings = [...container.querySelectorAll("h2")];
  const title = headings.find(h => /^ingredients(?:\s|$)/i.test(h.textContent.trim()));
  if (!title) return;
  const items = [];
  let node = title.nextElementSibling;
  while (node && node.tagName !== "H2" && !node.matches("[data-cooking-method], [data-variation-instructions]")) {
    if (node.matches("ul,ol")) items.push(...node.querySelectorAll(":scope > li"));
    if (node.tagName === "H3") {
      // Ingredient subsections may use their own lists before the next H2.
    }
    node = node.nextElementSibling;
  }
  if (!items.length) return;
  const activeItems = () => items.filter(li => !li.hidden);
  const ingredientText = li => (li.querySelector("[data-variation-text]") || li).textContent.replace(/\s+/g, " ").trim();
  const toolbar = document.createElement("div");
  toolbar.className = "recipe-kitchen-tools no-print";
  const progress = document.createElement("span");
  progress.className = "recipe-kitchen-progress";
  const copy = document.createElement("button");
  copy.className = "secondary";
  copy.type = "button";
  copy.textContent = "Copy shopping list";
  const update = () => {
    const active = activeItems();
    const done = active.filter(li => li.querySelector("input:checked")).length;
    progress.textContent = done + " / " + active.length + " ingredients checked";
  };
  items.forEach(li => {
    const label = document.createElement("label");
    label.className = "recipe-ingredient-label";
    const check = document.createElement("input");
    check.type = "checkbox";
    check.setAttribute("aria-label", "Prepared " + ingredientText(li));
    check.addEventListener("change", update);
    label.append(check);
    while (li.firstChild) label.append(li.firstChild);
    li.append(label);
  });
  copy.addEventListener("click", async () => {
    const name = document.querySelector(".vt-placard-title")?.textContent.trim() || document.title;
    try {
      await navigator.clipboard.writeText(name + "\n\n" + activeItems().map(ingredientText).filter(Boolean).map(s => "- " + s).join("\n"));
      copy.textContent = "Copied!";
      copy.setAttribute("aria-live", "polite");
    } catch (_) {
      copy.textContent = "Copy unavailable";
    }
  });
  toolbar.append(copy, progress);
  title.after(toolbar);
  // Opt-in method choice. Without JavaScript, both named methods and both
  // water quantities remain readable, and no inert picker is displayed.
  const picker = container.querySelector("[data-method-choice]");
  const methodIngredient = container.querySelector("[data-method-ingredient]");
  const panels = [...container.querySelectorAll("[data-cooking-method]")];
  if (picker && methodIngredient && panels.length === 2) {
    const radios = [...picker.querySelectorAll('input[name="recipe-method"]')];
    const applyMethod = method => {
      if (!["primary", "alternate"].includes(method)) return;
      const quantity = methodIngredient.dataset[method];
      if (!quantity) return;
      if (methodIngredient.textContent !== quantity) {
        methodIngredient.textContent = quantity;
        const check = methodIngredient.closest("li").querySelector("input");
        if (check) {
          check.checked = false;
          check.setAttribute("aria-label", "Prepared " + quantity);
        }
      }
      panels.forEach(panel => {
        panel.hidden = panel.dataset.cookingMethod !== method;
      });
      copy.textContent = "Copy shopping list";
      update();
    };
    radios.forEach(radio => radio.addEventListener("change", () => {
      if (radio.checked) applyMethod(radio.value);
    }));
    applyMethod(radios.find(radio => radio.checked)?.value || "primary");
    picker.hidden = false;
  }
  // Ingredient-group variations preserve shared checks and reset changed ones.
  const variationPicker = container.querySelector("[data-variation-choice]");
  const variationRows = items.filter(li => li.hasAttribute("data-variation-ingredient"));
  const variationPanels = [...container.querySelectorAll("[data-variation-instructions]")];
  if (variationPicker && variationRows.length && variationPanels.length > 1) {
    const radios = [...variationPicker.querySelectorAll('input[name="recipe-variation"]')];
    let selected;
    const applyVariation = value => {
      if (!radios.some(radio => radio.value === value)) return;
      variationRows.forEach(li => {
        li.hidden = li.dataset.variationIngredient !== value;
        li.querySelector("[data-variation-label]").hidden = true;
        if (selected !== value) li.querySelector("input").checked = false;
      });
      variationPanels.forEach(panel => panel.hidden = panel.dataset.variationInstructions !== value);
      selected = value;
      copy.textContent = "Copy shopping list";
      update();
    };
    radios.forEach(radio => radio.addEventListener("change", () => {
      if (radio.checked) applyVariation(radio.value);
    }));
    applyVariation(radios.find(radio => radio.checked)?.value || "primary");
    variationPicker.hidden = false;
  }
  update();
})();