"""Styling constants for the digital twin Gradio app."""

GOLD = "#ecad0a"
BLUE = "#209dd7"
PURPLE = "#753991"

EXAMPLES = [
    "Tell me about your background and experience.",
    "What kinds of projects are you working on now?",
    "What are your strongest technical skills?",
    "How can I get in touch with you?",
]

CSS = """
:root, .dark {
  --twin-bg: #212121;
  --twin-surface: #2f2f2f;
  --twin-border: #424242;
  --twin-text: #ececec;
  --twin-muted: #9b9b9b;
}
body:not(.dark) {
  --twin-bg: #ffffff;
  --twin-surface: #f4f4f4;
  --twin-border: #e3e3e3;
  --twin-text: #0d0d0d;
  --twin-muted: #6e6e6e;
}

footer { display: none !important; }
html, body, gradio-app, .gradio-container { background: var(--twin-bg) !important; }

.gradio-container {
  width: 100% !important;
  max-width: 768px !important;
  margin: 0 auto !important;
  padding: 16px !important;
  color: var(--twin-text) !important;
  font-family: Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
}
.gradio-container h1 {
  font-size: 18px !important;
  font-weight: 600 !important;
  text-align: center !important;
  color: var(--twin-text) !important;
}

/* Chat area blends into the page */
.chatbot, .chatbot.block, .bubble-wrap {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}
.chatbot > .block-label, .chatbot > label { display: none !important; }

/* Messages */
.message-row { animation: twin-in .25s ease-out; }
@keyframes twin-in {
  from { opacity: 0; transform: translateY(6px); }
  to   { opacity: 1; transform: none; }
}
.message-row .message, .message-row .prose, .message-row .prose p {
  font-size: 15px !important;
  line-height: 1.65 !important;
  color: var(--twin-text) !important;
}
.message-row.user-row .message {
  background: var(--twin-surface) !important;
  border: 0 !important;
  border-radius: 22px !important;
  box-shadow: none !important;
  padding: 10px 18px !important;
}
.message-row.bot-row .message {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
  padding: 4px 0 !important;
}

/* Input: one rounded bar */
.gradio-container .input-container {
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border) !important;
  border-radius: 28px !important;
  padding: 6px 8px !important;
  align-items: center !important;
}
.gradio-container textarea {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
  color: var(--twin-text) !important;
  font-size: 15px !important;
}
.gradio-container textarea::placeholder { color: var(--twin-muted) !important; }
.gradio-container .submit-button, .gradio-container .stop-button {
  background: var(--twin-text) !important;
  color: var(--twin-bg) !important;
  border-radius: 50% !important;
  width: 36px !important;
  height: 36px !important;
  min-width: 36px !important;
  padding: 0 !important;
}

/* Example prompts */
.chatbot .example {
  background: transparent !important;
  border: 1px solid var(--twin-border) !important;
  border-radius: 16px !important;
  color: var(--twin-muted) !important;
  transition: background .15s ease, color .15s ease;
}
.chatbot .example:hover {
  background: var(--twin-surface) !important;
  color: var(--twin-text) !important;
}

.gradio-container .gr-group, .gradio-container .styler { background: transparent !important; border: 0 !important; box-shadow: none !important; }

/* No boxes around the chat or input */
.gradio-container .block, .gradio-container .form {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}
.message-row.user-row .message .message { padding: 0 !important; }
.message-row.user-row .message button { padding: 0 !important; }

@media (prefers-reduced-motion: reduce) { .message-row { animation: none; } }
"""

JS = """
() => {
  document.title = 'Digital Twin';

  const focusInput = () => {
    const areas = document.querySelectorAll('textarea');
    if (areas.length) areas[areas.length - 1].focus();
  };
  setTimeout(focusInput, 300);

  // Re-focus the message field whenever Gradio re-enables it
  // (i.e. after the assistant finishes responding).
  const watchTextarea = (area) => {
    if (area.dataset.twinWatched) return;
    area.dataset.twinWatched = '1';
    let wasDisabled = area.disabled || area.readOnly;
    new MutationObserver(() => {
      const isDisabled = area.disabled || area.readOnly;
      if (wasDisabled && !isDisabled) area.focus();
      wasDisabled = isDisabled;
    }).observe(area, { attributes: true, attributeFilter: ['disabled', 'readonly'] });
  };

  const scan = () => document.querySelectorAll('textarea').forEach(watchTextarea);
  setTimeout(scan, 500);
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}
"""
