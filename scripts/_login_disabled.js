// login.js – handles login → splash → main app
document.addEventListener("DOMContentLoaded", () => {
  const loginForm = document.getElementById("loginForm");
  const loginPage = document.getElementById("loginPage");
  const splash = document.getElementById("splash");
  const mainApp = document.getElementById("mainApp");
  const headerLogo = document.getElementById("headerLogo");
  const rideControls = document.getElementById("rideControls");
  const panelContainer = document.getElementById("panelContainer");

  if (!loginForm) return;

  loginForm.addEventListener("submit", (e) => {
    e.preventDefault();

    const u = document.getElementById("username").value.trim();
    const p = document.getElementById("password").value.trim();
    if (!u || !p) {
      alert("Enter username and password");
      return;
    }

    // show splash then main app
    loginPage.classList.add("hidden");
    splash.classList.remove("hidden");

    setTimeout(() => {
      splash.classList.add("hidden");
      headerLogo.style.opacity = "1";
      mainApp.classList.remove("hidden");

      // simple animation hooks
      rideControls?.classList.add("animate-slide-up-fade");
      rideControls?.style.setProperty("opacity", "1");
      panelContainer?.classList.add("justify-center");
    }, 2500);
  });
});
