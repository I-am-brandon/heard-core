let currentListId = null;
let currentShareId = null;

const API = ""; // empty means "same origin" (works with ngrok)

// DOM references
const currentListIdSpan = document.getElementById("current-list-id");
const currentShareIdSpan = document.getElementById("current-share-id");
const publicUrlSpan = document.getElementById("public-url");
const itemsTableBody = document.querySelector("#items-table tbody");
const statsDiv = document.getElementById("stats");

// CREATE LIST
document.getElementById("create-list-form").addEventListener("submit", async (e) => {
  e.preventDefault();

  const name = document.getElementById("list-name").value.trim();
  const owner = document.getElementById("list-owner").value.trim();

  if (!name || !owner) {
    alert("List name and owner are required");
    return;
  }

  const resp = await fetch(`${API}/lists`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name, owner })
  });

  if (!resp.ok) {
    alert("Failed to create list");
    return;
  }

  const data = await resp.json();

  currentListId = data.id;
  currentShareId = data.share_id;

  currentListIdSpan.textContent = currentListId;
  currentShareIdSpan.textContent = currentShareId;
  publicUrlSpan.textContent = `${window.location.origin}/lists/public/${currentShareId}`;

  await loadList(currentListId);
});

// ADD ITEM TO CURRENT LIST
document.getElementById("add-item-form").addEventListener("submit", async (e) => {
  e.preventDefault();

  if (!currentListId) {
    alert("Create or select a list first");
    return;
  }

  const name = document.getElementById("item-name").value.trim();
  const priceStr = document.getElementById("item-price").value.trim();
  const url = document.getElementById("item-url").value.trim() || null;
  const notes = document.getElementById("item-notes").value.trim() || null;

  if (!name) {
    alert("Item name required");
    return;
  }

  const price = priceStr ? parseFloat(priceStr) : null;

  const resp = await fetch(`${API}/items/lists/${currentListId}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name, price, url, notes })
  });

  if (!resp.ok) {
    alert("Failed to add item");
    return;
  }

  // clear fields
  document.getElementById("item-name").value = "";
  document.getElementById("item-price").value = "";
  document.getElementById("item-url").value = "";
  document.getElementById("item-notes").value = "";

  await loadList(currentListId);
});

// ADD ITEM BY ID
document.getElementById("add-item-by-id-form").addEventListener("submit", async (e) => {
  e.preventDefault();

  const listId = document.getElementById("by-id-list-id").value.trim();
  const name = document.getElementById("by-id-item-name").value.trim();
  const priceStr = document.getElementById("by-id-item-price").value.trim();
  const url = document.getElementById("by-id-item-url").value.trim() || null;
  const notes = document.getElementById("by-id-item-notes").value.trim() || null;

  if (!listId || !name) {
    alert("List ID and item name required");
    return;
  }

  const price = priceStr ? parseFloat(priceStr) : null;

  const resp = await fetch(`${API}/items/lists/${listId}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name, price, url, notes })
  });

  if (!resp.ok) {
    alert("Failed to add item to that list");
    return;
  }

  // Treat that list as "current"
  currentListId = listId;
  currentListIdSpan.textContent = listId;

  await loadList(listId);
});

// LOAD LIST DETAILS
async function loadList(listId) {
  const resp = await fetch(`${API}/lists/${listId}`);
  if (!resp.ok) {
    alert("Failed to load list details");
    return;
  }
  const data = await resp.json();

  const stats = data.stats;
  statsDiv.textContent =
    `Total: ${stats.total_items} | ` +
    `Purchased: ${stats.purchased_items} | ` +
    `Remaining: ${stats.remaining_items} | ` +
    `Cost: $${stats.total_estimated_cost.toFixed(2)}`;

  itemsTableBody.innerHTML = "";

  data.items.forEach((item) => {
    const tr = document.createElement("tr");

    const nameTd = document.createElement("td");
    nameTd.textContent = item.name;
    if (item.purchased) {
      nameTd.classList.add("purchased");
    }

    const priceTd = document.createElement("td");
    priceTd.textContent = item.price != null ? `$${item.price.toFixed(2)}` : "-";

    const purchasedTd = document.createElement("td");
    purchasedTd.textContent = item.purchased ? "Yes" : "No";

    const actionTd = document.createElement("td");
    const btn = document.createElement("button");
    btn.textContent = item.purchased ? "Unmark" : "Mark Purchased";
    btn.onclick = async () => {
      await fetch(`${API}/items/${item.id}/purchase?purchased=${!item.purchased}`, {
        method: "PATCH",
      });
      await loadList(listId);
    };
    actionTd.appendChild(btn);

    tr.appendChild(nameTd);
    tr.appendChild(priceTd);
    tr.appendChild(purchasedTd);
    tr.appendChild(actionTd);

    itemsTableBody.appendChild(tr);
  });
}
