console.log("App.js loaded");

let restaurants = [];
let cart = [];

const API = window.location.origin;

async function loadRestaurants(){
  const res = await fetch(`${API}/api/restaurants`);
  restaurants = await res.json();
  console.log("Loaded restaurants:", restaurants);
  render(restaurants);
}

function render(list){
  const div = document.getElementById("restaurant-list");
  div.innerHTML = "";
  list.forEach(r => {
    div.innerHTML += `
      <div class="card">
        <h3>${r.name}</h3>
        <p>⭐ ${r.rating} • ${r.time}</p>
        <p>${r.category}</p>
        <p class="offer">${r.offer}</p>
        <button onclick="addToCart('${r._id}', '${r.name}')">Add to Cart</button>
      </div>`;
  });
}

function filterRestaurants(){
  const q = document.getElementById("search").value.toLowerCase();
  render(restaurants.filter(r => r.name.toLowerCase().includes(q)));
}

function addToCart(id, name){
  cart.push({id, name});
  updateCart();
}

function updateCart(){
  const div = document.getElementById("cart");
  div.innerHTML = cart.map(i => `<li>${i.name}</li>`).join("");
}

async function placeOrder(){
  if(cart.length === 0){
    alert("Cart is empty");
    return;
  }

  const res = await fetch(`${API}/orders`, {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify({
      user_id: "demo-user",
      restaurant_id: cart[0].id,
      items: cart.map(i => i.name)
    })
  });

  const data = await res.json();
  alert("Order placed successfully!");
  cart = [];
  updateCart();
}

loadRestaurants();

