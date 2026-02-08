
const toggle = document.getElementById("themeToggle");
const html = document.documentElement;

toggle.onclick = () => {
    const theme = html.getAttribute("data-theme") === "light" ? "dark" : "light";
    html.setAttribute("data-theme", theme);
    toggle.textContent = theme === "dark" ? "☀️" : "🌙";
};


document.getElementById("locationBtn").onclick = () => {
    navigator.geolocation.getCurrentPosition(pos => {
        const lat = pos.coords.latitude;
        const lon = pos.coords.longitude;
        window.location.href = `/?lat=${lat}&lon=${lon}`;
    });
};
