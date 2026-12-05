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
    } catch (error) {
      result.textContent = "Не удалось отправить код. Попробуй ещё раз.";
      result.className = "result error";
    } finally {
      button.disabled = false;
    }
  });
});
