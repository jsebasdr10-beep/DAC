# Reglas permanentes de seguridad: página del evento

Este repositorio es **público**: no subir aquí claves, archivos `.env`, datos de personas, informes de seguridad ni documentos internos. El informe completo de seguridad está en un repositorio privado de la empresa.

## Contenido y código
1. El sitio es estático y **no recoge datos**. Si algún día se agrega un formulario, debe enviar los datos a una función de servidor (nunca directo a una base de datos desde el navegador) y seguir las reglas del repositorio privado `dac-patrocinadores`.
2. No agregar analítica, píxeles ni scripts de terceros sin revisarlo antes.
3. No usar manejadores en línea (`onclick="..."`): la política de seguridad los bloquea. `tools/csp.py` falla si encuentra uno.

## Política de seguridad del navegador (CSP)
4. Los scripts de `index.html` y `guia.html` se autorizan por su huella. **Después de cualquier cambio en las páginas**, ejecutar en este orden:
   ```
   python3 tools/construir_pagina.py tools/plantilla/cut-short-ebc5b7e.html
   python3 tools/construir_guia.py
   python3 tools/csp.py
   python3 tools/probar_csp.py
   ```
   Sin `csp.py`, el navegador bloquearía los scripts nuevos y las animaciones dejarían de funcionar.
5. Si se usan imágenes o fuentes de un dominio nuevo, añadir **solo ese dominio** en `tools/csp.py`. Nunca `*`, `'unsafe-inline'` en scripts ni `'unsafe-eval'`.
6. No quitar `frame-ancestors 'none'` ni `X-Frame-Options: DENY` (evitan que otro sitio incruste la página para engañar).

## Publicación
7. `main` publica a producción automáticamente. Probar antes con `tools/probar_csp.py`.
8. Los archivos internos (`tools/`, `*.py`) no se publican (`.vercelignore`).
9. Para revertir: Vercel → Deployments → último despliegue bueno → Promote to Production.
10. Verificación en dos pasos (2FA) en GitHub y Vercel.
