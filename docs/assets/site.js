const statusMessage = document.querySelector('#copy-status');

async function copyText(text) {
  if (navigator.clipboard && window.isSecureContext) {
    try {
      await navigator.clipboard.writeText(text);
      return;
    } catch {
      // Fall back to the selection-based copy command.
    }
  }

  const activeElement = document.activeElement;
  const field = document.createElement('textarea');
  field.value = text;
  field.className = 'visually-hidden';
  field.readOnly = true;
  document.body.append(field);
  field.select();
  let copied;
  try {
    copied = document.execCommand('copy');
  } finally {
    field.remove();
    activeElement?.focus({ preventScroll: true });
  }
  if (!copied) throw new Error('Copy unavailable');
}

function addCopyButton(content, container, label) {
  const bar = document.createElement('div');
  bar.className = 'copy-bar';
  const button = document.createElement('button');
  button.className = 'copy-button';
  button.type = 'button';
  button.textContent = label;
  let reset;
  button.addEventListener('click', async () => {
    try {
      await copyText(content.textContent.trimEnd());
      statusMessage.textContent = 'Kopiert.';
      button.textContent = 'Kopiert';
    } catch {
      statusMessage.textContent = 'Bitte markiere und kopiere den Text manuell.';
      button.textContent = 'Manuell kopieren';
    }
    clearTimeout(reset);
    reset = setTimeout(() => {
      button.textContent = label;
      statusMessage.textContent = '';
    }, 2200);
  });
  bar.append(button);
  container.append(bar);
}

for (const code of document.querySelectorAll('.prose pre > code')) {
  const pre = code.parentElement;
  const container = document.createElement('div');
  container.className = 'code-block';
  pre.before(container);
  addCopyButton(code, container, 'Code kopieren');
  container.append(pre);
}

for (const prompt of document.querySelectorAll('.prose blockquote')) {
  const text = prompt.querySelector('p');
  if (text) addCopyButton(text, prompt, 'Prompt kopieren');
}
