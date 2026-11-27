// Menú móvil: abre/cierra el panel de anclas (< 1120 px). Único JS del sitio.
(function () {
  var btn = document.querySelector('.menu-btn');
  var head = document.querySelector('.header');
  if (!btn || !head) return;
  function cerrar() {
    head.classList.remove('is-open');
    btn.setAttribute('aria-expanded', 'false');
    btn.setAttribute('aria-label', 'Abrir menú');
  }
  btn.addEventListener('click', function () {
    var abierto = head.classList.toggle('is-open');
    btn.setAttribute('aria-expanded', String(abierto));
    btn.setAttribute('aria-label', abierto ? 'Cerrar menú' : 'Abrir menú');
  });
  document.querySelectorAll('.nav a').forEach(function (a) { a.addEventListener('click', cerrar); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { cerrar(); btn.focus(); } });
})();
