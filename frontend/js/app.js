/**
 * Assistente Supermercado - Chat Client
 * Responsive, acessível e performante
 */

(function () {
  'use strict';

  const API_BASE = window.location.origin;
  const messagesEl = document.getElementById('messages');
  const welcomeEl = document.getElementById('welcome');
  const chatForm = document.getElementById('chatForm');
  const messageInput = document.getElementById('messageInput');
  const sendBtn = document.getElementById('sendBtn');
  const clearBtn = document.getElementById('clearBtn');
  const statusEl = document.getElementById('status');
  const messageTemplate = document.getElementById('messageTemplate');
  const typingTemplate = document.getElementById('typingTemplate');

  // Estado
  let isProcessing = false;

  // Detectar base URL para API (útil em proxies)
  function getApiUrl(path) {
    return `${API_BASE}${path}`;
  }

  // Verificar saúde da API
  async function checkHealth() {
    try {
      const res = await fetch(getApiUrl('/api/health'));
      const data = await res.json();
      if (data.agent_ready) {
        statusEl.classList.remove('offline');
        statusEl.querySelector('span:last-child').textContent = 'Conectado';
      } else {
        statusEl.classList.add('offline');
        statusEl.querySelector('span:last-child').textContent = 'Aguardando';
      }
    } catch {
      statusEl.classList.add('offline');
      statusEl.querySelector('span:last-child').textContent = 'Offline';
    }
  }

  // Adicionar mensagem ao chat
  function addMessage(role, text, isError = false) {
    const clone = messageTemplate.content.cloneNode(true);
    const msg = clone.querySelector('.message');
    const textEl = msg.querySelector('.message-text');

    msg.dataset.role = role;
    msg.classList.add(`message-${role}`);

    if (role === 'user') {
      msg.querySelector('.message-avatar').innerHTML = `
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
          <circle cx="12" cy="7" r="4"/>
        </svg>
      `;
    } else {
      msg.querySelector('.message-avatar').innerHTML = `
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
        </svg>
      `;
      if (isError) msg.classList.add('error-message');
    }

    textEl.textContent = text;
    messagesEl.appendChild(clone);
  }

  // Mostrar indicador de digitação
  function showTyping() {
    const clone = typingTemplate.content.cloneNode(true);
    clone.querySelector('.message').id = 'typingIndicator';
    messagesEl.appendChild(clone);
  }

  function hideTyping() {
    const el = document.getElementById('typingIndicator');
    if (el) el.remove();
  }

  // Enviar mensagem e obter resposta
  async function sendMessage(text) {
    if (!text.trim() || isProcessing) return;

    isProcessing = true;
    sendBtn.disabled = true;
    messageInput.disabled = true;

    welcomeEl?.classList.add('hidden');

    addMessage('user', text.trim());
    messageInput.value = '';
    resizeTextarea();

    showTyping();
    scrollToBottom();

    try {
      const res = await fetch(getApiUrl('/api/chat'), {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: text.trim() }),
      });

      const data = await res.json().catch(() => ({}));

      if (!res.ok) {
        throw new Error(data.detail || data.message || `Erro ${res.status}`);
      }

      hideTyping();
      addMessage('assistant', data.response || 'Sem resposta.');
    } catch (err) {
      hideTyping();
      addMessage('assistant', `Erro: ${err.message}`, true);
    } finally {
      isProcessing = false;
      sendBtn.disabled = false;
      messageInput.disabled = false;
      messageInput.focus();
      scrollToBottom();
    }
  }

  function scrollToBottom() {
    requestAnimationFrame(() => {
      messagesEl.scrollTop = messagesEl.scrollHeight;
    });
  }

  function resizeTextarea() {
    const ta = messageInput;
    ta.style.height = 'auto';
    ta.style.height = Math.min(ta.scrollHeight, 120) + 'px';
  }

  // Eventos
  chatForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const text = messageInput.value.trim();
    if (text) sendMessage(text);
  });

  messageInput.addEventListener('input', resizeTextarea);
  messageInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      chatForm.dispatchEvent(new Event('submit'));
    }
  });

  clearBtn.addEventListener('click', () => {
    const msgs = messagesEl.querySelectorAll('.message');
    msgs.forEach((m) => m.remove());
    welcomeEl?.classList.remove('hidden');
    messageInput.focus();
  });

  messagesEl.addEventListener('click', (e) => {
    const suggestion = e.target.closest('.suggestion');
    if (suggestion?.dataset.msg) {
      sendMessage(suggestion.dataset.msg);
    }
  });

  // Inicialização
  checkHealth();
  setInterval(checkHealth, 30000);
  messageInput.focus();
})();
