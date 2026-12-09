// анимация ASCII-логотипа «как в консоли»:
// 1) по буквам печатается команда,
// 2) построчно выводится арт (как результат программы),
// 3) в конце появляется новая строка с мигающим курсором,
// 4) логотип плавно уходит в фон и мягко «дышит» (это делает CSS).

const logo = document.querySelector(".ascii-logo");

if (logo) {
  const COMMAND = "$ python3 logo.py";
  const TYPE_SPEED = 60; // мс на одну букву команды
  const LINE_SPEED = 60; // мс на одну строку арта

  // берём арт из <pre> и убираем пустые строки в начале и в конце
  const lines = logo.textContent.replace(/^\n+|\n+$/g, "").split("\n");

  // части «консоли»: команда, арт, последняя строка и курсор
  const prompt = document.createElement("span");
  prompt.className = "ascii-logo__prompt";

  const art = document.createElement("span");
  art.className = "ascii-logo__art";

  const lastLine = document.createElement("span");
  lastLine.className = "ascii-logo__prompt";

  const cursor = document.createElement("span");
  cursor.className = "ascii-logo__cursor";
  cursor.textContent = "█";

  // заранее задаём итоговый размер блока (строки арта + команда + последняя строка),
  // чтобы логотип не «прыгал» по экрану, пока растёт
  const longest = Math.max(COMMAND.length, ...lines.map((line) => line.length)) + 1;
  logo.style.minWidth = longest + "ch";
  logo.style.minHeight = (lines.length + 2) * 1.1 + "em";

  logo.textContent = "";
  logo.append(prompt, cursor);

  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if (reduceMotion) {
    // без анимации: сразу показываем всё целиком
    prompt.textContent = COMMAND + "\n";
    art.textContent = lines.join("\n") + "\n";
    lastLine.textContent = "$ ";
    logo.append(art, lastLine, cursor);
    logo.classList.add("ascii-logo--ready");
  } else {
    typeCommand();
  }

  // шаг 1: печатаем команду по одной букве
  function typeCommand() {
    let typed = 0;
    const timer = setInterval(() => {
      typed += 1;
      prompt.textContent = COMMAND.slice(0, typed);
      if (typed >= COMMAND.length) {
        clearInterval(timer);
        prompt.textContent += "\n";
        setTimeout(printArt, 300); // короткая пауза, будто нажали Enter
      }
    }, TYPE_SPEED);
  }

  // шаг 2: выводим арт построчно, курсор всегда в конце
  function printArt() {
    logo.append(art, cursor);
    let shown = 0;
    const timer = setInterval(() => {
      shown += 1;
      art.textContent = lines.slice(0, shown).join("\n");
      if (shown >= lines.length) {
        clearInterval(timer);
        finish();
      }
    }, LINE_SPEED);
  }

  // шаг 3: новая строка с курсором, затем логотип уходит в фон
  function finish() {
    art.textContent += "\n";
    lastLine.textContent = "$ ";
    logo.append(lastLine, cursor);
    logo.classList.add("ascii-logo--ready");
  }
}
