const menuToggle = document.querySelector('.menu-toggle');
const menu = document.querySelector('#menu');
menuToggle?.addEventListener('click', () => {
  const open = menu.classList.toggle('open');
  menuToggle.setAttribute('aria-expanded', String(open));
  menuToggle.setAttribute('aria-label', open ? 'Fechar menu' : 'Abrir menu');
});
menu?.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
  menu.classList.remove('open'); menuToggle?.setAttribute('aria-expanded','false');
}));
document.querySelector('#year').textContent = new Date().getFullYear();

const form = document.querySelector('#quote-form');
const message = document.querySelector('#form-message');
form?.addEventListener('submit', async (event) => {
  event.preventDefault(); message.textContent = ''; message.className = 'form-message';
  if (!form.reportValidity()) return;
  const payload = Object.fromEntries(new FormData(form).entries());
  const button = form.querySelector('button[type="submit"]');
  button.disabled = true; button.textContent = 'Enviando...';
  try {
    const response = await fetch(form.action, {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
    const data = await response.json();
    if (!response.ok) throw new Error(data.message || 'Não foi possível enviar.');
    message.textContent = data.message || 'Solicitação enviada com sucesso!'; message.classList.add('success'); form.reset();
  } catch (error) {
    message.textContent = error.message === 'Failed to fetch' ? 'Não foi possível conectar ao servidor. Confira se o backend está iniciado.' : error.message;
    message.classList.add('error');
  } finally {button.disabled = false; button.textContent = 'Enviar solicitação';}
});
