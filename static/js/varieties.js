document.addEventListener("DOMContentLoaded", () => {
  const flavorSelect = document.getElementById("variety_id");
  const priceInput = document.getElementById("price");
  const costHint = document.getElementById("ingredient-cost-hint");
  if (!flavorSelect || !priceInput || !costHint) return;

  flavorSelect.addEventListener("change", () => {
    const selected = flavorSelect.selectedOptions[0];
    priceInput.value = selected.dataset.price;
    costHint.textContent = `$${selected.dataset.cost} each to make`;
  });
});
