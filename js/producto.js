// Página de producto: tarjetas de variante (cambian la foto principal), cantidad y botón «Pedir por Instagram» (copia el texto y abre el DM).
// «Agregar a mi cotización» guarda el producto en la lista de js/cotizacion.js (varios productos en un solo DM).
// Sin precios ni pagos. Si falla el portapapeles, deja el texto visible para copiarlo a mano.
(function () {
  var f = document.querySelector('[data-compra]');
  if (!f) return;
  var DM = 'https://ig.me/m/blanksquid.tats';
  var toast = document.querySelector('[data-toast]');
  var area = document.querySelector('[data-texto]');
  var wrap = document.querySelector('[data-texto-wrap]');
  var nombreSel = document.querySelector('[data-sel-nombre]');
  var incSel = document.querySelector('[data-sel-incluye]');

  // Las tarjetas de variante van fuera del <form> (debajo de la foto), por eso se buscan en el documento.
  function opcionElegida() { return document.querySelector('input[name="opcion"]:checked'); }
  function elegido() { var r = opcionElegida(); return r ? r.value : ''; }
  function cantidad() {
    var r = f.querySelector('input[name="cantidad"]:checked');
    if (!r) return '1';
    if (r.value !== '3+') return r.value;
    var n = parseInt(f.querySelector('input[name="cantidad_num"]').value, 10);
    return String(isNaN(n) || n < 3 ? 3 : n);
  }
  function texto() {
    var d = f.dataset, l = ['Hola BlankSquid, quiero pedir:', 'Producto: ' + d.nombre];
    if (d.marca) l.push('Marca: ' + d.marca);
    if (d.etiqueta) l.push(d.etiqueta + ': ' + (elegido() || 'por definir'));
    l.push('Cantidad: ' + cantidad());
    if (d.indica) l.push('Te indico también: ' + d.indica);
    l.push('Lo vi en: ' + location.href.split('#')[0]);
    return l.join('\n');
  }
  function actualizar() {
    area.value = texto();
    if (nombreSel) {
      var r = opcionElegida();
      nombreSel.textContent = r ? r.value : 'elige una opción';
      if (incSel) {
        var inc = r && r.getAttribute('data-incluye');
        incSel.hidden = !inc;
        incSel.textContent = inc ? 'Incluye: ' + inc : '';
      }
    }
  }
  function copiar(t) {
    var ok = false;
    try {
      var ta = document.createElement('textarea');
      ta.value = t; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select(); ok = document.execCommand('copy'); document.body.removeChild(ta);
    } catch (e) { ok = false; }
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(t).then(function () { return true; }, function () { return ok; });
    }
    return Promise.resolve(ok);
  }
  function pedir(ev, t) {
    ev.preventDefault();
    area.value = t;
    copiar(t).then(function (ok) {
      toast.hidden = false;
      if (ok) {
        toast.textContent = 'Texto copiado, pégalo en el chat';
        window.__bsUltimoPedido = t;
        if (!window.__bsSinNavegar) setTimeout(function () { window.location.href = DM; }, 1200);
      } else {
        toast.textContent = 'No pudimos copiar: copia el texto de abajo y pégalo en el chat';
        wrap.open = true; area.focus(); area.select();
      }
    });
  }
  var caja = document.querySelector('[data-principal]');
  function cambiarFoto() {
    var r = opcionElegida();
    if (!caja || !r) return;
    var src = r.getAttribute('data-src');
    if (!src) return;
    var img = caja.querySelector('img');
    if (!img) {
      img = document.createElement('img');
      caja.textContent = '';
      caja.appendChild(img);
    }
    img.className = 'prod__foto' + (r.getAttribute('data-chica') === '1' ? ' foto--chica' : '');
    img.setAttribute('width', r.getAttribute('data-w'));
    img.setAttribute('height', r.getAttribute('data-h'));
    img.alt = r.getAttribute('data-alt') || '';
    img.src = src;
  }
  document.addEventListener('change', function (ev) {
    if (ev.target && ev.target.name === 'opcion') { cambiarFoto(); actualizar(); }
  });
  f.addEventListener('change', actualizar);
  f.addEventListener('input', actualizar);
  var btn = document.querySelector('[data-pedido]');
  if (btn) btn.addEventListener('click', function (ev) { pedir(ev, texto()); });
  var agregar = document.querySelector('[data-agregar]');
  if (agregar) agregar.addEventListener('click', function () {
    var d = f.dataset;
    var ok = window.BSCotizacion && window.BSCotizacion.agregar({
      slug: d.slug || '', nombre: d.nombre, marca: d.marca || '', etiqueta: d.etiqueta || '',
      opcion: elegido(), cantidad: cantidad(), indica: d.indica || '', url: location.href.split('#')[0]
    });
    toast.hidden = false;
    toast.textContent = '';
    if (ok) {
      toast.appendChild(document.createTextNode('Agregado a tu cotización. '));
      var a = document.createElement('a');
      a.href = '../../cotizacion/';
      a.className = 'toast__a';
      a.textContent = 'Ver mi cotización';
      toast.appendChild(a);
    } else {
      toast.textContent = 'Tu navegador no deja guardar la lista: usa «Pedir por Instagram».';
    }
  });
  var combo = document.querySelector('[data-pedido-combo]');
  if (combo) combo.addEventListener('click', function (ev) {
    var items = combo.getAttribute('data-pedido-combo').split(' | ');
    var l = ['Hola BlankSquid, quiero cotizar estos ' + items.length + ' productos:'];
    items.forEach(function (x, i) { l.push((i + 1) + '. ' + x); });
    l.push('Lo vi en: ' + location.href.split('#')[0]);
    pedir(ev, l.join('\n'));
  });
  // Pestaña activa según la sección visible
  var tabs = document.querySelectorAll('.tabs__a[href^="#"]:not(.tabs__arriba)');
  if ('IntersectionObserver' in window && tabs.length) {
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) {
        if (!en.isIntersecting) return;
        tabs.forEach(function (a) {
          if (a.getAttribute('href') === '#' + en.target.id) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
        });
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    tabs.forEach(function (a) { var s = document.querySelector(a.getAttribute('href')); if (s) io.observe(s); });
  }
  actualizar();
})();
