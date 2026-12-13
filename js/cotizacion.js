// Lista de cotización (decisión de Diego, 13-dic-2026): el cliente junta varios productos y manda
// un solo mensaje por el DM de Instagram. No es tienda: sin precios, pagos ni checkout.
// La lista vive solo en este navegador (localStorage, clave «bsCotizacion»); no se manda a ningún servidor
// y no usa cookies. Si el navegador no deja guardar, el botón avisa y queda «Pedir por Instagram».
(function () {
  var CLAVE = 'bsCotizacion';
  var DM = 'https://ig.me/m/blanksquid.tats';
  var MAX = 999;

  function leer() {
    try {
      var l = JSON.parse(window.localStorage.getItem(CLAVE) || '[]');
      return Array.isArray(l) ? l.filter(function (x) { return x && x.nombre; }) : [];
    } catch (e) { return []; }
  }
  function guardar(l) {
    try { window.localStorage.setItem(CLAVE, JSON.stringify(l)); return true; } catch (e) { return false; }
  }
  function num(v) {
    var n = parseInt(v, 10);
    return isNaN(n) || n < 1 ? 1 : Math.min(n, MAX);
  }

  function pintarContador() {
    var n = leer().length;
    document.querySelectorAll('[data-cot-n]').forEach(function (el) {
      el.textContent = n ? String(n) : '';
      el.hidden = !n;
    });
  }

  // item: {slug, nombre, marca, etiqueta, opcion, cantidad, indica, url}
  function agregar(item) {
    var l = leer();
    var igual = l.filter(function (x) { return x.slug === item.slug && (x.opcion || '') === (item.opcion || ''); })[0];
    if (igual) igual.cantidad = num(num(igual.cantidad) + num(item.cantidad));
    else { item.cantidad = num(item.cantidad); l.push(item); }
    var ok = guardar(l);
    pintarContador();
    return ok;
  }

  function linea(x, i) {
    var t = (i + 1) + '. ' + x.nombre + (x.marca ? ' (' + x.marca + ')' : '');
    if (x.etiqueta) t += ' · ' + x.etiqueta + ': ' + (x.opcion || 'por definir');
    t += ' · Cantidad: ' + num(x.cantidad);
    if (x.indica) t += ' · Te indico también: ' + x.indica;
    return t;
  }
  function textoLista(l) {
    var t = ['Hola BlankSquid, quiero cotizar ' + (l.length === 1 ? 'este producto:' : 'estos ' + l.length + ' productos:')];
    l.forEach(function (x, i) { t.push(linea(x, i)); });
    return t.join('\n');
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

  window.BSCotizacion = { agregar: agregar, leer: leer };

  // ---------- Página «Mi carrito»
  var raiz = document.querySelector('[data-cot]');
  if (raiz) {
    var lista = raiz.querySelector('[data-cot-lista]');
    var vacia = raiz.querySelector('[data-cot-vacia]');
    var acciones = raiz.querySelector('[data-cot-acciones]');
    var area = raiz.querySelector('[data-cot-texto]');
    var wrap = raiz.querySelector('[data-cot-texto-wrap]');
    var toast = raiz.querySelector('[data-cot-toast]');
    // Miniaturas (Diego, 13-dic-2026): foto del producto o de la variante elegida; si no hay, el ícono de la categoría.
    var minis = {};
    try { minis = JSON.parse((raiz.querySelector('[data-cot-minis]') || {}).textContent || '{}') || {}; } catch (e) { minis = {}; }
    var miniDe = function (x) {
      var m = minis[x.slug];
      if (!m) return null;
      var v = m.v && x.opcion ? m.v[x.opcion] : '';
      return { src: v || m.src, foto: !!(v || m.foto) };
    };

    var pintar = function () {
      var l = leer();
      lista.textContent = '';
      l.forEach(function (x, i) {
        var li = document.createElement('li');
        li.className = 'cot__item';
        var prod = document.createElement('div');
        prod.className = 'cot__prod';
        var mi = miniDe(x);
        if (mi && mi.src) {
          var img = document.createElement('img');
          img.className = 'cot__mini' + (mi.foto ? '' : ' cot__mini--icono');
          img.src = mi.src; img.alt = ''; img.width = 64; img.height = 64;
          img.loading = 'lazy'; img.decoding = 'async';
          prod.appendChild(img);
        }
        var info = document.createElement('div');
        info.className = 'cot__info';
        var n = document.createElement(x.url ? 'a' : 'span');
        n.className = 'cot__n';
        n.textContent = x.nombre;
        if (x.url) n.href = x.url;
        info.appendChild(n);
        if (x.marca) { var m = document.createElement('span'); m.className = 'cot__m'; m.textContent = x.marca; info.appendChild(m); }
        if (x.etiqueta) { var o = document.createElement('span'); o.className = 'cot__o'; o.textContent = x.etiqueta + ': ' + (x.opcion || 'por definir'); info.appendChild(o); }
        prod.appendChild(info);
        li.appendChild(prod);
        var ctl = document.createElement('div');
        ctl.className = 'cot__ctl';
        var lab = document.createElement('label');
        lab.className = 'cot__cant';
        var sp = document.createElement('span');
        sp.textContent = 'Cantidad';
        var inp = document.createElement('input');
        inp.type = 'number'; inp.min = '1'; inp.max = String(MAX); inp.inputMode = 'numeric';
        inp.value = String(num(x.cantidad));
        inp.setAttribute('data-i', String(i));
        lab.appendChild(sp); lab.appendChild(inp);
        var q = document.createElement('button');
        q.type = 'button'; q.className = 'cot__quitar'; q.textContent = 'Quitar';
        q.setAttribute('data-quitar', String(i));
        q.setAttribute('aria-label', 'Quitar ' + x.nombre + (x.opcion ? ' (' + x.opcion + ')' : ''));
        ctl.appendChild(lab); ctl.appendChild(q);
        li.appendChild(ctl);
        lista.appendChild(li);
      });
      lista.hidden = !l.length;
      acciones.hidden = !l.length;
      vacia.hidden = !!l.length;
      area.value = l.length ? textoLista(l) : '';
      pintarContador();
    };

    lista.addEventListener('change', function (ev) {
      var i = ev.target.getAttribute('data-i');
      if (i === null) return;
      var l = leer();
      if (l[i]) { l[i].cantidad = num(ev.target.value); guardar(l); }
      pintar();
    });
    lista.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-quitar]');
      if (!b) return;
      var l = leer();
      l.splice(parseInt(b.getAttribute('data-quitar'), 10), 1);
      guardar(l);
      pintar();
    });
    raiz.querySelector('[data-cot-vaciar]').addEventListener('click', function () {
      if (!window.confirm('¿Vaciar tu carrito?')) return;
      guardar([]);
      pintar();
    });
    raiz.querySelector('[data-cot-enviar]').addEventListener('click', function (ev) {
      ev.preventDefault();
      var t = textoLista(leer());
      area.value = t;
      copiar(t).then(function (ok) {
        toast.hidden = false;
        if (ok) {
          toast.textContent = 'Lista copiada, pégala en el chat';
          window.__bsUltimoPedido = t;
          if (!window.__bsSinNavegar) setTimeout(function () { window.location.href = DM; }, 1200);
        } else {
          toast.textContent = 'No pudimos copiar: copia el texto de abajo y pégalo en el chat';
          wrap.open = true; area.focus(); area.select();
        }
      });
    });
    window.addEventListener('storage', function (ev) { if (ev.key === CLAVE) pintar(); });
    pintar();
  } else {
    pintarContador();
    window.addEventListener('storage', function (ev) { if (ev.key === CLAVE) pintarContador(); });
  }
})();
