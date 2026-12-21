const tabs = document.querySelectorAll(".task-tab");
const panels = document.querySelectorAll(".task-panel");

tabs.forEach((tab) => {
  tab.addEventListener("click", () => {
    tabs.forEach((item) => item.classList.toggle("active", item === tab));
    panels.forEach((panel) => {
      panel.hidden = panel.dataset.panel !== tab.dataset.task;
    });
  });
});

// после проверки обновляем счётчик попыток и отметку «решено»
function updateProgress(form, data) {
  const panel = form.closest(".task-panel");
  if (!panel) return;

  if (typeof data.attempts === "number") {
    const counter = panel.querySelector(".attempt-count");
    if (counter) counter.textContent = data.attempts;
  }

  if (data.solved) {
    const badge = panel.querySelector(".solved-badge");
    if (badge) badge.hidden = false;

    const tab = document.querySelector(`.task-tab[data-task="${panel.dataset.panel}"]`);
    if (tab && !tab.classList.contains("solved")) {
      tab.classList.add("solved");
      tab.title += " — решено";

      const progress = document.getElementById("section-progress");
      if (progress) {
        const solved = document.querySelectorAll(".task-tab.solved").length;
        progress.textContent = `Решено ${solved} / ${progress.dataset.total}`;
      }
    }
  }
}

document.querySelectorAll(".check-form").forEach((form) => {
  form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const button = form.querySelector("button[type='submit']");
    const result = form.querySelector(".result");
    const token = form.querySelector("[name=csrfmiddlewaretoken]").value;

    button.disabled = true;
    result.className = "result";
    result.textContent = "Проверяем…";

    try {
      const response = await fetch(form.dataset.url, {
        method: "POST",
        headers: { "X-CSRFToken": token },
        body: new FormData(form),
      });
      const data = await response.json();
      result.textContent = data.details;
      result.className = "result " + data.status;
      updateProgress(form, data);
    } catch (error) {
      result.textContent = "Не удалось отправить код. Попробуй ещё раз.";
      result.className = "result error";
    } finally {
      button.disabled = false;
    }
  });
});
