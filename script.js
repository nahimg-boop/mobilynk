// =========================================================================
// CONFIGURACIÓN DE WHATSAPP
// Reemplaza "1XXXXXXXXXX" con tu número real de WhatsApp Business o personal.
// Incluye el código de país (1 para EE. UU.), SIN signo "+", espacios ni guiones.
// Ejemplo: para (305) 555-0199 usa -> const WHATSAPP_NUMBER = "13055550199";
// =========================================================================
const WHATSAPP_NUMBER = "14078668625";

const LANGUAGE_STORAGE_KEY = "mobilynk_lang";

const TRANSLATIONS = {
  es: {
    meta: {
      title: "MOBILYNK | Líneas Empresariales 5G T-Mobile & Verizon Business",
      description:
        "Reduce hasta un 30% la factura móvil de tu empresa con cobertura empresarial 5G de T-Mobile y Verizon Business. Asesoría B2B bilingüe para equipos de 1 a +50 líneas.",
      ogTitle: "MOBILYNK · Líneas Empresariales 5G T-Mobile & Verizon Business",
      ogDescription:
        "Reduce hasta un 30% la factura móvil de tu empresa. Auditoría gratuita en menos de 24 horas y atención directa por WhatsApp.",
      ogLocale: "es_US"
    },
    "brand.aria": "MOBILYNK Inicio",
    "nav.aria": "Navegación principal",
    "nav.packages": "Paquetes",
    "nav.benefits": "Ventajas",
    "nav.audit": "Auditoría gratis",
    "nav.cta": "Cotizar",
    "langSwitch.aria": "Seleccionar idioma",
    "hero.eyebrowAria": "Socio B2B de T-Mobile y Verizon Business",
    "hero.eyebrowHtml":
      'Socio B2B · <strong class="accent-tmobile">T-Mobile</strong> &amp; <strong class="accent-verizon">Verizon</strong> Business',
    "hero.title":
      "Reduce hasta un 30% la factura móvil de tu empresa con cobertura empresarial 5G",
    "hero.subtitle":
      "Asesoría personalizada para equipos de 1 a +50 líneas. Migración sin interrupciones, renovación de equipos y soporte directo en español e inglés.",
    "hero.waCta": "Cotizar líneas por WhatsApp",
    "hero.auditCta": "Solicitar revisión gratis de factura",
    "hero.metricsAria": "Indicadores clave del servicio",
    "hero.metric1Value": "Hasta 30%",
    "hero.metric1Label": "Ahorro en factura mensual",
    "hero.metric2Value": "< 24 hrs",
    "hero.metric2Label": "Comparativa personalizada",
    "hero.metric3Value": "0 cortes",
    "hero.metric3Label": "Portabilidad de tus números",
    "heroCard.aria": "Resumen de soluciones empresariales",
    "heroCard.kicker": "Cobertura nacional 5G Business",
    "heroCard.title": "Comparamos las 2 redes líderes para tu negocio",
    "heroCard.tmobileDesc":
      "Alta velocidad 5G, precios competitivos por volumen y flexibilidad para equipos móviles.",
    "heroCard.verizonDesc":
      "Cobertura robusta en carretera, zonas industriales y operación crítica en campo.",
    "heroCard.footer":
      "Evaluamos cobertura real en tu código postal antes de migrar.",
    "plans.kicker": "Planes B2B a tu medida",
    "plans.title": "Paquetes por tamaño de equipo",
    "plans.subtitle":
      "Selecciona el rango de líneas de tu empresa y recibe una cotización directa con tarifas comerciales vigentes.",
    "plans.cta": "Cotizar este plan",
    "plans.p1.range": "1 a 5 líneas",
    "plans.p1.name": "Pequeños Equipos",
    "plans.p1.desc":
      "Ideal para contratistas, consultorios y negocios locales que buscan conectividad confiable y soporte rápido.",
    "plans.p1.f1": "Datos 5G ilimitados empresariales",
    "plans.p1.f2": "Hotspot móvil incluido para trabajo en calle",
    "plans.p1.f3": "Atención directa por WhatsApp sin filas",
    "plans.p2.range": "6 a 20 líneas",
    "plans.p2.tag": "Más Popular",
    "plans.p2.name": "Empresas en Crecimiento",
    "plans.p2.desc":
      "Diseñado para equipos operativos y comerciales que necesitan mejores costos por línea y control centralizado.",
    "plans.p2.f1": "Mejores tarifas escalonadas por volumen",
    "plans.p2.f2": "Opciones de equipos incluidos y renovación",
    "plans.p2.f3": "Gestión unificada de facturación empresarial",
    "plans.p3.range": "+20 líneas",
    "plans.p3.name": "Flotas y Corporativos",
    "plans.p3.desc":
      "Soluciones escalables para compañías con cuadrillas, logística, ventas en ruta o múltiples sucursales.",
    "plans.p3.f1": "Cotización corporativa 100% personalizada",
    "plans.p3.f2": "Conectividad para empleados y tablets en campo",
    "plans.p3.f3": "Soporte prioritario y seguimiento dedicado",
    "benefits.kicker": "Enfoque 100% empresarial",
    "benefits.title": "¿Por qué contratar con MOBILYNK?",
    "benefits.subtitle":
      "Eliminamos la fricción de negociar con operadores tradicionales para que ahorres tiempo y presupuesto desde el primer mes.",
    "benefits.b1.title": "Atención directa por WhatsApp",
    "benefits.b1.desc":
      "Hablas con un asesor real asignado a tu cuenta, sin esperas telefónicas, menús automáticos ni call centers.",
    "benefits.b2.title": "Auditoría gratuita de tu factura",
    "benefits.b2.desc":
      "Revisamos cargos ocultos, planes sobredimensionados y descuentos disponibles para detectar ahorros concretos.",
    "benefits.b3.title": "Portabilidad sin cortar el servicio",
    "benefits.b3.desc":
      "Conservas los mismos números telefónicos de tu equipo con una transición coordinada y cero tiempo muerto.",
    "benefits.b4.title": "Soporte bilingüe (Español e Inglés)",
    "benefits.b4.desc":
      "Acompañamiento claro en el idioma que prefieras, tanto durante la cotización como después de activar tus líneas.",
    "audit.kicker": "Sin costo ni compromiso",
    "audit.title": "Auditoría Gratuita de Factura",
    "audit.leadHtml":
      "Envíanos una foto o captura de tu última factura telefónica por WhatsApp y recibe una <strong>comparativa clara de ahorro en menos de 24 horas</strong>.",
    "audit.step1": "Completa estos 3 datos rápidos de tu negocio.",
    "audit.step2":
      "Se abrirá WhatsApp con tu mensaje listo y adjuntas la foto de tu factura.",
    "audit.step3":
      "Recibes opciones comparadas de T-Mobile y Verizon Business en menos de 24 h.",
    "form.companyLabel": "Nombre de la empresa",
    "form.companyPlaceholder": "Ej. Servicios Eléctricos Rivera LLC",
    "form.linesLabel": "Cantidad aproximada de líneas",
    "form.linesPlaceholder": "Ej. 8",
    "form.chipsAria": "Accesos rápidos de cantidad de líneas",
    "form.chip20": "+20",
    "form.carrierLabel": "Operador actual",
    "form.carrierPlaceholder": "Selecciona tu operador actual",
    "form.carrierOther": "Otro operador",
    "form.submit": "Enviar datos y revisar mi factura",
    "form.note":
      "Tus datos no se almacenan en servidores externos; se envían directamente a nuestro chat oficial de WhatsApp.",
    "footer.brand":
      "© 2026 MOBILYNK · Asesoría Independiente B2B para T-Mobile & Verizon Business",
    "footer.legal":
      "MOBILYNK es un socio/distribuidor autorizado independiente especializado en soluciones móviles para empresas. T-Mobile®, Verizon® y sus respectivos logotipos son marcas registradas propiedad de sus titulares respectivos. Los ahorros estimados dependen del plan actual, cantidad de líneas y calificación comercial vigente.",
    "floating.label": "Cotizar por WhatsApp",
    errors: {
      company: "Por favor escribe el nombre de tu empresa.",
      lines: "Indica una cantidad aproximada de líneas (mínimo 1).",
      carrier: "Selecciona tu operador telefónico actual."
    },
    wa: {
      default: "Hola MOBILYNK, quiero cotizar líneas telefónicas empresariales 5G.",
      hero: "Hola MOBILYNK, quiero cotizar líneas móviles empresariales 5G para mi negocio.",
      plan1:
        "Hola MOBILYNK, me interesa cotizar el plan para Pequeños Equipos (1 a 5 líneas).",
      plan2:
        "Hola MOBILYNK, me interesa cotizar el plan Más Popular para Empresas en Crecimiento (6 a 20 líneas).",
      plan3:
        "Hola MOBILYNK, me interesa una cotización para Flotas y Corporativos (+20 líneas).",
      floating:
        "Hola MOBILYNK, vengo desde su página web y quiero cotizar líneas empresariales por WhatsApp."
    },
    buildAuditMessage: (company, lines, carrier) =>
      [
        "Hola MOBILYNK, quiero solicitar una auditoría gratuita de factura para mi empresa:",
        `• Empresa: ${company}`,
        `• Cantidad aprox. de líneas: ${lines}`,
        `• Operador actual: ${carrier}`,
        "Les adjunto la foto de mi última factura para recibir la comparativa de ahorro en menos de 24 horas."
      ].join("\n")
  },
  en: {
    meta: {
      title: "MOBILYNK | 5G Business Mobile Lines — T-Mobile & Verizon Business",
      description:
        "Cut your business mobile bill by up to 30% with 5G business coverage from T-Mobile and Verizon Business. Bilingual B2B advisory for teams of 1 to 50+ lines.",
      ogTitle: "MOBILYNK · 5G Business Mobile Lines — T-Mobile & Verizon Business",
      ogDescription:
        "Cut your business mobile bill by up to 30%. Free bill audit in under 24 hours and direct WhatsApp support.",
      ogLocale: "en_US"
    },
    "brand.aria": "MOBILYNK Home",
    "nav.aria": "Main navigation",
    "nav.packages": "Plans",
    "nav.benefits": "Benefits",
    "nav.audit": "Free Audit",
    "nav.cta": "Quote",
    "langSwitch.aria": "Select language",
    "hero.eyebrowAria": "B2B Partner for T-Mobile and Verizon Business",
    "hero.eyebrowHtml":
      'B2B Partner · <strong class="accent-tmobile">T-Mobile</strong> &amp; <strong class="accent-verizon">Verizon</strong> Business',
    "hero.title":
      "Cut your business mobile bill by up to 30% with 5G business coverage",
    "hero.subtitle":
      "Personalized advisory for teams of 1 to 50+ lines. Zero-downtime migration, device upgrades, and direct bilingual support in English and Spanish.",
    "hero.waCta": "Get a Quote on WhatsApp",
    "hero.auditCta": "Request a Free Bill Audit",
    "hero.metricsAria": "Key service metrics",
    "hero.metric1Value": "Up to 30%",
    "hero.metric1Label": "Monthly bill savings",
    "hero.metric2Value": "< 24 hrs",
    "hero.metric2Label": "Custom comparison",
    "hero.metric3Value": "0 downtime",
    "hero.metric3Label": "Keep your existing numbers",
    "heroCard.aria": "Business solutions overview",
    "heroCard.kicker": "Nationwide 5G Business Coverage",
    "heroCard.title": "We compare the 2 leading networks for your business",
    "heroCard.tmobileDesc":
      "High-speed 5G, competitive volume pricing, and flexible plans for mobile teams.",
    "heroCard.verizonDesc":
      "Reliable coverage on highways, industrial zones, and mission-critical field operations.",
    "heroCard.footer":
      "We verify real coverage in your ZIP code before you switch.",
    "plans.kicker": "Tailored B2B Plans",
    "plans.title": "Packages by Team Size",
    "plans.subtitle":
      "Select your company's line range and receive a direct quote with current business rates.",
    "plans.cta": "Quote This Plan",
    "plans.p1.range": "1 to 5 lines",
    "plans.p1.name": "Small Teams",
    "plans.p1.desc":
      "Ideal for contractors, offices, and local businesses looking for reliable connectivity and fast support.",
    "plans.p1.f1": "Unlimited 5G business data",
    "plans.p1.f2": "Mobile hotspot included for field work",
    "plans.p1.f3": "Direct WhatsApp support with no wait times",
    "plans.p2.range": "6 to 20 lines",
    "plans.p2.tag": "Most Popular",
    "plans.p2.name": "Growing Businesses",
    "plans.p2.desc":
      "Built for operations and sales teams that need lower per-line costs and centralized account control.",
    "plans.p2.f1": "Better tiered volume pricing",
    "plans.p2.f2": "Included device options and upgrades",
    "plans.p2.f3": "Unified business billing management",
    "plans.p3.range": "20+ lines",
    "plans.p3.name": "Fleets & Enterprise",
    "plans.p3.desc":
      "Scalable solutions for companies with field crews, logistics, route sales, or multiple locations.",
    "plans.p3.f1": "100% custom corporate pricing",
    "plans.p3.f2": "Connectivity for employees and field tablets",
    "plans.p3.f3": "Priority support and dedicated account follow-up",
    "benefits.kicker": "100% Business-Focused",
    "benefits.title": "Why Choose MOBILYNK?",
    "benefits.subtitle":
      "We remove the hassle of dealing with traditional carriers so you save time and budget from month one.",
    "benefits.b1.title": "Direct WhatsApp Support",
    "benefits.b1.desc":
      "Talk to a dedicated advisor assigned to your account—no phone queues, automated menus, or call centers.",
    "benefits.b2.title": "Free Bill Audit",
    "benefits.b2.desc":
      "We review hidden fees, oversized plans, and available business discounts to uncover concrete savings.",
    "benefits.b3.title": "Seamless Number Porting",
    "benefits.b3.desc":
      "Keep all of your team's existing phone numbers with a coordinated switch and zero service interruption.",
    "benefits.b4.title": "Bilingual Support (English & Spanish)",
    "benefits.b4.desc":
      "Clear guidance in the language you prefer, both during quoting and after your lines are activated.",
    "audit.kicker": "Free & No Obligation",
    "audit.title": "Free Business Bill Audit",
    "audit.leadHtml":
      "Send us a photo or screenshot of your latest phone bill on WhatsApp and receive a <strong>clear savings comparison in under 24 hours</strong>.",
    "audit.step1": "Fill in these 3 quick details about your business.",
    "audit.step2":
      "WhatsApp will open with your message ready—just attach a photo of your bill.",
    "audit.step3":
      "Receive side-by-side T-Mobile and Verizon Business options in under 24 hours.",
    "form.companyLabel": "Company Name",
    "form.companyPlaceholder": "e.g. Rivera Electrical Services LLC",
    "form.linesLabel": "Approximate Number of Lines",
    "form.linesPlaceholder": "e.g. 8",
    "form.chipsAria": "Quick line count presets",
    "form.chip20": "20+",
    "form.carrierLabel": "Current Carrier",
    "form.carrierPlaceholder": "Select current carrier",
    "form.carrierOther": "Other carrier",
    "form.submit": "Send Details & Audit My Bill",
    "form.note":
      "Your information is never stored on external servers; it is sent directly to our official WhatsApp chat.",
    "footer.brand":
      "© 2026 MOBILYNK · Independent B2B Advisory for T-Mobile & Verizon Business",
    "footer.legal":
      "MOBILYNK is an independent authorized partner/dealer specializing in mobile solutions for businesses. T-Mobile®, Verizon®, and their respective logos are registered trademarks of their respective owners. Estimated savings depend on current plan, line count, and business qualification.",
    "floating.label": "Quote on WhatsApp",
    errors: {
      company: "Please enter your company name.",
      lines: "Please enter an approximate number of lines (minimum 1).",
      carrier: "Please select your current carrier."
    },
    wa: {
      default: "Hi MOBILYNK, I'd like a quote for 5G business mobile lines.",
      hero: "Hi MOBILYNK, I would like a quote for 5G business mobile lines for my company.",
      plan1:
        "Hi MOBILYNK, I'm interested in a quote for the Small Teams plan (1 to 5 lines).",
      plan2:
        "Hi MOBILYNK, I'm interested in a quote for the Most Popular Growing Businesses plan (6 to 20 lines).",
      plan3:
        "Hi MOBILYNK, I'm interested in a quote for Fleets & Enterprise (20+ lines).",
      floating:
        "Hi MOBILYNK, I'm visiting your website and would like a quote for business lines on WhatsApp."
    },
    buildAuditMessage: (company, lines, carrier) =>
      [
        "Hi MOBILYNK, I'd like to request a free business bill audit for my company:",
        `• Company: ${company}`,
        `• Approx. number of lines: ${lines}`,
        `• Current carrier: ${carrier}`,
        "I'm attaching a photo of my latest bill to receive a savings comparison in under 24 hours."
      ].join("\n")
  }
};

let currentLang = "es";
let activeErrorKey = "";

/**
 * Obtiene el idioma inicial desde ?lang=en|es o localStorage, con fallback a español.
 * @returns {"es" | "en"}
 */
function getInitialLanguage() {
  try {
    const params = new URLSearchParams(window.location.search);
    const paramLang = (params.get("lang") || "").toLowerCase();
    if (paramLang === "es" || paramLang === "en") {
      return paramLang;
    }
  } catch (_) {
    // Ignorar errores de URLSearchParams en entornos antiguos
  }

  try {
    const saved = localStorage.getItem(LANGUAGE_STORAGE_KEY);
    if (saved === "es" || saved === "en") {
      return saved;
    }
  } catch (_) {
    // Algunos navegadores embebidos restringen localStorage
  }

  return "es";
}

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

/**
 * Aplica el idioma seleccionado a todo el documento, metadatos, botones y enlaces de WhatsApp.
 * @param {"es" | "en"} lang
 * @param {boolean} persist
 */
function applyLanguage(lang, persist = true) {
  const safeLang = TRANSLATIONS[lang] ? lang : "es";
  const dict = TRANSLATIONS[safeLang];
  currentLang = safeLang;

  document.documentElement.lang = safeLang;
  document.title = dict.meta.title;

  const metaDescription = document.querySelector('meta[name="description"]');
  if (metaDescription) {
    metaDescription.setAttribute("content", dict.meta.description);
  }
  const ogTitle = document.querySelector('meta[property="og:title"]');
  if (ogTitle) {
    ogTitle.setAttribute("content", dict.meta.ogTitle);
  }
  const ogDesc = document.querySelector('meta[property="og:description"]');
  if (ogDesc) {
    ogDesc.setAttribute("content", dict.meta.ogDescription);
  }
  const ogLocale = document.querySelector('meta[property="og:locale"]');
  if (ogLocale) {
    ogLocale.setAttribute("content", dict.meta.ogLocale);
  }

  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.getAttribute("data-i18n");
    if (key && typeof dict[key] === "string") {
      el.textContent = dict[key];
    }
  });

  document.querySelectorAll("[data-i18n-html]").forEach((el) => {
    const key = el.getAttribute("data-i18n-html");
    if (key && typeof dict[key] === "string") {
      el.innerHTML = dict[key];
    }
  });

  document.querySelectorAll("[data-i18n-placeholder]").forEach((el) => {
    const key = el.getAttribute("data-i18n-placeholder");
    if (key && typeof dict[key] === "string") {
      el.setAttribute("placeholder", dict[key]);
    }
  });

  document.querySelectorAll("[data-i18n-aria]").forEach((el) => {
    const key = el.getAttribute("data-i18n-aria");
    if (key && typeof dict[key] === "string") {
      el.setAttribute("aria-label", dict[key]);
    }
  });

  document.querySelectorAll(".js-wa-link").forEach((link) => {
    const waKey = link.getAttribute("data-wa-key");
    const message =
      (waKey && dict.wa[waKey]) ||
      link.getAttribute("data-wa-message") ||
      dict.wa.default;
    link.setAttribute("data-wa-message", message);
    link.setAttribute("href", buildWhatsAppUrl(message));
  });

  document.querySelectorAll(".lang-btn").forEach((btn) => {
    const isCurrent = btn.getAttribute("data-lang") === safeLang;
    btn.classList.toggle("is-active", isCurrent);
    btn.setAttribute("aria-pressed", String(isCurrent));
  });

  const formError = document.getElementById("form-error");
  if (formError && activeErrorKey && dict.errors[activeErrorKey]) {
    formError.textContent = dict.errors[activeErrorKey];
  }

  if (persist) {
    try {
      localStorage.setItem(LANGUAGE_STORAGE_KEY, safeLang);
    } catch (_) {
      // Ignorar si el navegador restringe almacenamiento local
    }
  }
}

document.addEventListener("DOMContentLoaded", () => {
  // 1. Inicializar idioma (ES por defecto, o EN según preferencia/URL) y conectar botones ES/EN
  const langButtons = document.querySelectorAll(".lang-btn");
  langButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const targetLang = btn.getAttribute("data-lang");
      if (targetLang && targetLang !== currentLang) {
        applyLanguage(targetLang, true);
      }
    });
  });

  applyLanguage(getInitialLanguage(), false);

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
      activeErrorKey = "";
      formError.textContent = "";
    };

    companyInput.addEventListener("input", clearError);
    linesInput.addEventListener("input", clearError);
    carrierSelect.addEventListener("change", clearError);

    auditForm.addEventListener("submit", (event) => {
      event.preventDefault();

      const dict = TRANSLATIONS[currentLang] || TRANSLATIONS.es;
      const company = companyInput.value.trim();
      const lines = linesInput.value.trim();
      const carrier = carrierSelect.value.trim();

      if (!company) {
        activeErrorKey = "company";
        formError.textContent = dict.errors.company;
        companyInput.focus();
        return;
      }

      if (!lines || Number(lines) < 1) {
        activeErrorKey = "lines";
        formError.textContent = dict.errors.lines;
        linesInput.focus();
        return;
      }

      if (!carrier) {
        activeErrorKey = "carrier";
        formError.textContent = dict.errors.carrier;
        carrierSelect.focus();
        return;
      }

      clearError();

      const selectedOption = carrierSelect.options[carrierSelect.selectedIndex];
      const carrierLabel =
        (selectedOption && selectedOption.textContent.trim()) || carrier;
      const message = dict.buildAuditMessage(company, lines, carrierLabel);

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
