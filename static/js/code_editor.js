const INDENT = "    ";

const PYTHON_KEYWORDS = new Set([
  "False", "None", "True", "and", "as", "assert", "async", "await", "break",
  "class", "continue", "def", "del", "elif", "else", "except", "finally",
  "for", "from", "global", "if", "import", "in", "is", "lambda", "nonlocal",
  "not", "or", "pass", "raise", "return", "try", "while", "with", "yield",
]);

const PYTHON_TOKEN =
  /(#[^\n]*)|("""[\s\S]*?"""|'''[\s\S]*?'''|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|\b(\d+(?:\.\d+)?)\b|\b([A-Za-z_]\w*)\b/g;

function escapeHtml(text) {
  return text
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

function highlightPython(code) {
  let html = "";
  let lastIndex = 0;

  for (const match of code.matchAll(PYTHON_TOKEN)) {
    const [token, comment, string, number, word] = match;
    html += escapeHtml(code.slice(lastIndex, match.index));

    let className = "";
    if (comment) {
      className = "tok-comment";
    } else if (string) {
      className = "tok-string";
    } else if (number) {
      className = "tok-number";
    } else if (PYTHON_KEYWORDS.has(word)) {
      className = "tok-keyword";
    } else if (/^[ \t]*\(/.test(code.slice(match.index + token.length))) {
      className = "tok-function";
    }

    const safeToken = escapeHtml(token);
    html += className ? `<span class="${className}">${safeToken}</span>` : safeToken;
    lastIndex = match.index + token.length;
  }

  return html + escapeHtml(code.slice(lastIndex));
}

function insertText(textarea, text) {
  textarea.setRangeText(text, textarea.selectionStart, textarea.selectionEnd, "end");
  textarea.dispatchEvent(new Event("input", { bubbles: true }));
}

function outdentCurrentLine(textarea) {
  const value = textarea.value;
  const cursor = textarea.selectionStart;
  const lineStart = value.lastIndexOf("\n", cursor - 1) + 1;
  const line = value.slice(lineStart, cursor);
  const match = line.match(/^ {1,4}/);
  if (!match) {
    return;
  }

  const removed = match[0].length;
  textarea.setRangeText("", lineStart, lineStart + removed, "end");
  textarea.selectionStart = textarea.selectionEnd = Math.max(lineStart, cursor - removed);
  textarea.dispatchEvent(new Event("input", { bubbles: true }));
}

function handleKeydown(event, textarea) {
  if (event.ctrlKey || event.altKey || event.metaKey) {
    return;
  }

  if (event.key === "Tab") {
    event.preventDefault();
    if (event.shiftKey) {
      outdentCurrentLine(textarea);
    } else {
      insertText(textarea, INDENT);
    }
    return;
  }

  if (event.key !== "Enter" || event.shiftKey) {
    return;
  }

  const cursor = textarea.selectionStart;
  const lineStart = textarea.value.lastIndexOf("\n", cursor - 1) + 1;
  const line = textarea.value.slice(lineStart, cursor);
  const indent = line.match(/^[ \t]*/)[0];
  const extraIndent = /:\s*(#.*)?$/.test(line) ? INDENT : "";

  event.preventDefault();
  insertText(textarea, "\n" + indent + extraIndent);
}

function initEditor(container) {
  const textarea = container.querySelector("textarea");
  const highlight = container.querySelector(".code-highlight");
  const code = highlight.querySelector("code");

  const render = () => {
    code.innerHTML = highlightPython(textarea.value + "\n");
  };

  textarea.addEventListener("input", render);
  textarea.addEventListener("scroll", () => {
    highlight.scrollTop = textarea.scrollTop;
    highlight.scrollLeft = textarea.scrollLeft;
  });
  textarea.addEventListener("keydown", (event) => handleKeydown(event, textarea));

  render();
}

function wrapEditor(textarea) {
  const rows = Number(textarea.getAttribute("rows")) || 10;
  const lineHeight = parseFloat(getComputedStyle(textarea).lineHeight) || 22;
  const container = document.createElement("div");
  container.className = "code-editor";
  container.style.height = `${Math.ceil(rows * lineHeight + 34)}px`;

  const highlight = document.createElement("pre");
  highlight.className = "code-highlight";
  highlight.setAttribute("aria-hidden", "true");
  highlight.appendChild(document.createElement("code"));

  textarea.parentNode.insertBefore(container, textarea);
  container.appendChild(highlight);
  container.appendChild(textarea);
  initEditor(container);
}

document.querySelectorAll(".code-editor").forEach(initEditor);
document.querySelectorAll("textarea.code").forEach((textarea) => {
  if (!textarea.closest(".code-editor")) {
    wrapEditor(textarea);
  }
});
