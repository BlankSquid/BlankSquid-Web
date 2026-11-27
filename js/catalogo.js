(function () {
  "use strict";

  var AVISO = "[PENDIENTE: número WhatsApp]";

  function waHref(contacto) {
    var numero = (contacto && contacto.whatsapp ? String(contacto.whatsapp) : "").trim();
    if (!numero) return "";
    var texto = (contacto.whatsapp_mensaje || "Hola, me interesa cotizar con BlankSquid.");
    return "https://wa.me/" + numero.replace(/^\+/, "") + "?text=" + encodeURIComponent(texto);
  }

  function prepararBotonesWhatsApp(contacto) {
    var href = waHref(contacto);
    var botones = document.querySelectorAll(".js-whatsapp");
    botones.forEach(function (boton) {
      if (!href) {
        boton.setAttribute("href", "#");
        boton.setAttribute("aria-disabled", "true");
        boton.classList.add("is-pendiente");
        boton.addEventListener("click", function (ev) {
          ev.preventDefault();
        });
      } else {
        boton.setAttribute("href", href);
        boton.setAttribute("target", "_blank");
        boton.setAttribute("rel", "noopener");
        boton.removeAttribute("aria-disabled");
        boton.classList.remove("is-pendiente");
      }
    });
  }

  function tarjeta(cat, hayWhatsApp) {
    var articulo = document.createElement("article");
    articulo.className = "tarjeta";
    articulo.id = "cat-" + cat.id;

    if (cat.imagen) {
      var img = document.createElement("img");
      img.className = "tarjeta-imagen";
      img.src = cat.imagen;
      img.alt = "";
      img.width = 640;
      img.height = 400;
      img.loading = "lazy";
      articulo.appendChild(img);
    } else {
      var hueco = document.createElement("div");
      hueco.className = "tarjeta-hueco";
      hueco.setAttribute("aria-hidden", "true");
      hueco.textContent = "Imagen [PENDIENTE]";
      articulo.appendChild(hueco);
    }

    var h3 = document.createElement("h3");
    h3.textContent = cat.nombre || cat.id;
    articulo.appendChild(h3);

    if (cat.descripcion) {
      var p = document.createElement("p");
      p.textContent = cat.descripcion;
      articulo.appendChild(p);
    }

    var cta = document.createElement("a");
    cta.className = "boton boton-whatsapp js-whatsapp";
    cta.textContent = "Cotiza por WhatsApp";
    cta.setAttribute("aria-describedby", "aviso-whatsapp");
    if (!hayWhatsApp) {
      cta.href = "#";
      cta.setAttribute("aria-disabled", "true");
      cta.classList.add("is-pendiente");
      cta.addEventListener("click", function (ev) {
        ev.preventDefault();
      });
    }
    articulo.appendChild(cta);

    var nota = document.createElement("p");
    nota.className = "tarjeta-nota aviso-whatsapp";
    nota.textContent = hayWhatsApp ? "" : AVISO;
    if (!hayWhatsApp) articulo.appendChild(nota);

    return articulo;
  }

  function pintarCatalogo(data, contacto) {
    var grid = document.getElementById("grid-categorias");
    if (!grid) return;
    var categorias = (data && data.categorias ? data.categorias : [])
      .filter(function (c) { return c && c.visible !== false; })
      .sort(function (a, b) { return (a.orden || 0) - (b.orden || 0); });

    grid.replaceChildren();
    if (!categorias.length) {
      var vacio = document.createElement("p");
      vacio.textContent = "No hay categorías visibles en data/catalogo.json.";
      grid.appendChild(vacio);
      return;
    }

    var hayWhatsApp = Boolean(waHref(contacto));
    categorias.forEach(function (cat) {
      grid.appendChild(tarjeta(cat, hayWhatsApp));
    });
  }

  function errorEnGrid(mensaje) {
    var grid = document.getElementById("grid-categorias");
    if (!grid) return;
    grid.replaceChildren();
    var p = document.createElement("p");
    p.className = "estado-error";
    p.textContent = mensaje;
    grid.appendChild(p);
  }

  Promise.all([
    fetch("data/catalogo.json", { cache: "no-store" }).then(function (r) {
      if (!r.ok) throw new Error("No se pudo leer data/catalogo.json");
      return r.json();
    }),
    fetch("data/contacto.json", { cache: "no-store" }).then(function (r) {
      if (!r.ok) throw new Error("No se pudo leer data/contacto.json");
      return r.json();
    })
  ])
    .then(function (resultados) {
      var catalogo = resultados[0];
      var contacto = resultados[1];
      prepararBotonesWhatsApp(contacto);
      pintarCatalogo(catalogo, contacto);
    })
    .catch(function () {
      prepararBotonesWhatsApp(null);
      errorEnGrid("No se pudieron cargar las categorías. Revisa data/catalogo.json y data/contacto.json.");
    });
})();
