// =========================================================================
// CONFIGURACIÓN DE WHATSAPP
// Reemplaza "1XXXXXXXXXX" con tu número real de WhatsApp Business o personal.
// Incluye el código de país (1 para EE. UU.), SIN signo "+", espacios ni guiones.
// Ejemplo: para (305) 555-0199 usa -> const WHATSAPP_NUMBER = "13055550199";
// =========================================================================
const WHATSAPP_NUMBER = "14078668625";

/**
 * Genera el enlace oficial de WhatsApp con el mensaje codificado correctamente.
 * @param {string} message - Texto prellenado para iniciar la conversación.
 * @returns {string} URL lista para abrir en WhatsApp.
 */
function buildWhatsAppUrl(message) {
  const cleanNumber = String(WHATSAPP_NUMBER).replace(/[\s+()-]/g, "");
  return `https://wa.me/${cleanNumber}?text=${encodeURIComponent(message)}`;
}

/**
 * Abre el enlace de WhatsApp manejando también navegadores integrados (como Instagram),
 * donde window.open puede ser bloqueado si no se usa fallback.
 * @param {string} url
 */
function openWhatsApp(url) {
  const opened = window.open(url, "_blank", "noopener,noreferrer");
  if (!opened) {
    window.location.href = url;
  }
}

document.addEventListener("DOMContentLoaded", () => {
  // 1. Conectar dinámicamente todos los botones y enlaces de WhatsApp
  const waLinks = document.querySelectorAll(".js-wa-link");
  waLinks.forEach((link) => {
    const customMessage =
      link.getAttribute("data-wa-message") ||
      "Hola MOBILYNK, quiero cotizar líneas telefónicas empresariales 5G.";
    link.setAttribute("href", buildWhatsAppUrl(customMessage));
  });

  // 2. Chips rápidos de cantidad de líneas en el formulario de auditoría
  const linesInput = document.getElementById("lines-count");
  const chipButtons = document.querySelectorAll(".chip-btn");

  chipButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const presetLines = btn.getAttribute("data-lines");
      if (linesInput && presetLines) {
        linesInput.value = presetLines;
        linesInput.dispatchEvent(new Event("input", { bubbles: true }));
      }
      chipButtons.forEach((item) => item.classList.remove("is-active"));
      btn.classList.add("is-active");
    });
  });

  if (linesInput) {
    linesInput.addEventListener("input", () => {
      const value = Number(linesInput.value);
      chipButtons.forEach((btn) => {
        const preset = Number(btn.getAttribute("data-lines"));
        btn.classList.toggle("is-active", value === preset);
      });
    });
  }

  // 3. Formulario de "Auditoría Gratuita de Factura" -> WhatsApp
  const auditForm = document.getElementById("audit-form");
  const companyInput = document.getElementById("company-name");
  const carrierSelect = document.getElementById("current-carrier");
  const formError = document.getElementById("form-error");

  if (auditForm && companyInput && linesInput && carrierSelect && formError) {
    const clearError = () => {
      formError.textContent = "";
    };

    companyInput.addEventListener("input", clearError);
    linesInput.addEventListener("input", clearError);
    carrierSelect.addEventListener("change", clearError);

    auditForm.addEventListener("submit", (event) => {
      event.preventDefault();

      const company = companyInput.value.trim();
      const lines = linesInput.value.trim();
      const carrier = carrierSelect.value.trim();

      if (!company) {
        formError.textContent = "Por favor escribe el nombre de tu empresa.";
        companyInput.focus();
        return;
      }

      if (!lines || Number(lines) < 1) {
        formError.textContent = "Indica una cantidad aproximada de líneas (mínimo 1).";
        linesInput.focus();
        return;
      }

      if (!carrier) {
        formError.textContent = "Selecciona tu operador telefónico actual.";
        carrierSelect.focus();
        return;
      }

      clearError();

      const message = [
        "Hola MOBILYNK, quiero solicitar una auditoría gratuita de factura para mi empresa:",
        `• Empresa: ${company}`,
        `• Cantidad aprox. de líneas: ${lines}`,
        `• Operador actual: ${carrier}`,
        "Les adjunto la foto de mi última factura para recibir la comparativa de ahorro en menos de 24 horas."
      ].join("\n");

      openWhatsApp(buildWhatsAppUrl(message));
    });
  }

  // 4. Animación sutil de entrada para tarjetas al hacer scroll
  const revealItems = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && revealItems.length > 0) {
    const observer = new IntersectionObserver(
      (entries, obs) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            obs.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -24px 0px" }
    );

    revealItems.forEach((item) => observer.observe(item));
  } else {
    revealItems.forEach((item) => item.classList.add("is-visible"));
  }
});
