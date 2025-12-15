document.addEventListener("DOMContentLoaded", function () {
  // attendre la fin du rendu complet
  requestAnimationFrame(() => {
    let lastRemind = localStorage.getItem("mfuko_last_remind");
    const today = new Date().toISOString().slice(0, 10);

    // reminder NON bloquant pour Chart.js
    setTimeout(() => {
      if (lastRemind !== today) {
        if (confirm("N'oubliez pas d'ajouter vos transactions d'aujourd'hui ?")) {
          window.location.href = "/transactions/add/";
        }
        localStorage.setItem("mfuko_last_remind", today);
      }
    }, 300);
  });
});
