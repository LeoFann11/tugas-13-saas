const API_BASE_URL = "http://localhost:5000";
document.querySelector("#apiUrl").textContent = API_BASE_URL;

const output = document.querySelector("#output");

document.querySelector("#btnHealth").addEventListener("click", async () => {
  try {
    const res = await fetch(`${API_BASE_URL}/api/health`);
    const data = await res.json();
    output.textContent = JSON.stringify(data, null, 2);
  } catch (err) {
    output.textContent = `Gagal terhubung ke backend: ${err.message}`;
  }
});

document.querySelector("#btnTenants").addEventListener("click", async () => {
  try {
    const res = await fetch(`${API_BASE_URL}/api/tenants`);
    const data = await res.json();
    output.textContent = JSON.stringify(data, null, 2);
  } catch (err) {
    output.textContent = `Gagal memuat tenant: ${err.message}`;
  }
});