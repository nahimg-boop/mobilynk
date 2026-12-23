# MOBILYNK · Landing Page B2B

Landing page estática, mobile-first y sin dependencias de compilación para **MOBILYNK** (socio/distribuidor independiente B2B para T-Mobile y Verizon Business).

## Configurar tu número de WhatsApp

Abre `script.js` y reemplaza la constante en la línea 7:

```js
const WHATSAPP_NUMBER = "1XXXXXXXXXX";
```

Usa el código de país (`1` para EE. UU.) sin signo `+`, sin espacios ni guiones. Ejemplo: `"13055550199"`.

## Despliegue en 1 minuto

### Opción 1: Netlify Drop
1. Ve a [app.netlify.com/drop](https://app.netlify.com/drop).
2. Arrastra la carpeta `mobilynk` completa (`index.html`, `styles.css`, `script.js`).

### Opción 2: Vercel
1. Sube la carpeta a un repositorio de GitHub (o usa `npx vercel` dentro de la carpeta `mobilynk`).
2. Selecciona **Other / Static HTML** (no requiere comando de build; el directorio de salida es `.`).
