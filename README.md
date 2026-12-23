# MOBILYNK · Landing Page B2B (Netlify)

Landing page estática, mobile-first y lista para publicar en **Netlify** para **MOBILYNK** (socio/distribuidor independiente B2B para T-Mobile y Verizon Business).

## Configurar tu número de WhatsApp

En `script.js` (línea 7) está configurado el número de WhatsApp:

```js
const WHATSAPP_NUMBER = "14078668625";
```

Si alguna vez necesitas cambiarlo, usa el código de país (`1` para EE. UU.) sin signo `+`, sin espacios ni guiones.

## Despliegue en Netlify

El proyecto incluye `netlify.toml` listo para publicar desde la raíz (`.`) sin comando de compilación:

1. Entra a [app.netlify.com](https://app.netlify.com).
2. Haz clic en **Add new site** → **Import an existing project** → **GitHub**.
3. Elige el repositorio `nahimg-boop/mobilynk`.
4. Netlify detectará automáticamente `netlify.toml` (`Publish directory: .`, sin *Build command*).
5. Haz clic en **Deploy site**.
