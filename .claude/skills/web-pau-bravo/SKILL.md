---
name: web-pau-bravo
description: Trabajar en el sitio web de Pau Bravo (paubravo007.wordpress.com) en WordPress.com. Úsalo para cualquier cambio en sus páginas, menú, header, footer, entradas del Diario, logos o imágenes del sitio, o cuando Pau pida "mejorar la página", "agregar una sección", "subir videos", "escribir una entrada" o algo parecido. Trae el sistema de diseño, los bloques listos para copiar, los IDs del sitio y las trampas del plan gratis.
---

# Sitio web de Pau Bravo

Pau es bajista (Flores, La Yegua Negra, proyecto personal Aurea Solar), desarrolladora web
y consultora en protección de datos y prevención de riesgos, en Valparaíso, Chile.
Escribe en español chileno, a veces rápido y en mayúsculas: interpreta la intención, no la ortografía.
Trabaja como el mejor diseñador de webs de artistas: sobrio, minimalista, foco en la música
y en que la contraten, y que todo funcione bien en el celular.

## Datos del sitio

- Sitio: `paubravo007.wordpress.com`, **blog_id `234515179`** (úsalo como `wpcom_site`).
- Plan **gratis**, tema **Twenty Twenty-Four** (TT4), lanzado y público.
- IDs de páginas, entradas, categorías, medios y navegación: ver [reference.md](reference.md).

## Reglas del plan gratis (importante)

1. **Los estilos globales NO los ven los visitantes** (solo la admin logueada). Nunca uses
   `global-styles-update` para colores, CSS o tarjetas: pon **todo el estilo inline en cada bloque**
   (atributos `style` del bloque + el HTML con los mismos estilos).
2. **No se pueden instalar plugins** (requiere plan Business). Si Pau pregunta por plugins,
   explícalo y menciona que el plan Personal (~4 US$/mes) quita el banner y hace visibles los estilos globales.
3. No hay botón para purgar caché: WordPress.com limpia la caché de la página al guardar.
   Si Pau ve una versión vieja: Cmd/Ctrl+Shift+R, incógnito, o `?v=N` al final de la URL.
4. Desde el contenedor en la nube, la red bloquea `paubravo007.wordpress.com` (no hay capturas
   con Playwright). Para verificar usa `wpcom-rendered-page-get` (ve la página como visitante).

## Sistema de diseño (v4 "Magenta y cielo", desde 12 dic 2026)

Pau eligió la paleta L ("Magenta y cielo") de las propuestas oscuras. Todo el sitio (9 páginas,
header y footer) ya está en v4. La v3 "Blanco suizo" (blanco, negro e índigo `#4B3BFF`) y las v1/v2
quedaron descartadas: no volver a ellas. La estructura y la tipografía de la v3 se mantienen; solo
cambió el color.

| Uso | Color |
|---|---|
| Fondo | `#1A0F24` |
| Fondo alterno (secciones intercaladas) | `#22152F` |
| Cajas / tarjetas | `#2C1C3B` |
| Líneas | `#36244A` |
| Texto | `#F4EDF7` |
| Texto secundario | `#B9A9C4` |
| Magenta: líneas superiores 2px, bordes de botón secundario, cierres (CTA) | `#B23BC8` |
| Cielo: links, botón primario, títulos de columnas del footer | `#7FD3F0` |
| Cierre magenta (CTA final, Aurea en Música) | fondo `#B23BC8`, texto `#FFFFFF`, secundario `#F6E3FA` |
| Footer | fondo `#120A1A`, línea superior `#36244A` |
| Banda de suscripción | fondo `#7FD3F0`, texto `#1A0F24`, botón `#1A0F24` con texto blanco |

Las fotos de producto (pedales) conservan fondo `#FFFFFF` en la imagen.

Tipografía:
- Solo Inter (`"fontFamily":"body"`). Cardo ya no se usa, tampoco en citas (citas: Inter 600).
- H1: peso 800, `clamp(2.6rem, 7vw, 4.6rem)`, `letterSpacing` -0.04em, lh 1.
- H2: peso 800, `clamp(1.9rem, 4vw, 2.8rem)`, -0.035em, lh 1.05. H3: 1.2–1.35rem, 700–800.
- Sentence case siempre.
- Nada de: una sola palabra en otro color/cursiva, etiquetas en mayúsculas sobre títulos,
  "A · B · C", flechas → en links, emojis decorativos. Links y botones dicen la acción.
- Botones: primario cielo `#7FD3F0` con texto `#1A0F24`; secundario con el fondo de la sección,
  borde 1px `#B23BC8` y texto `#F4EDF7`. Sobre fondo magenta: primario `#1A0F24` con texto blanco,
  secundario magenta con borde blanco. Radio 8px. No píldoras.
- Radios: 12px fotos y cajas, 6px portadas de discos.
- Fotos de portada (cover) con overlay `#1A0F24` al 60% y texto blanco.
- Lo didáctico va en bloques `core/details` con línea inferior `#36244A`.
- Listas (entradas, fechas, proyectos, pedales): filas con línea, no tarjetas.
- Grupos de 3–4 servicios: columnas con línea superior 2px `#B23BC8`, sin caja.
- Secciones alternan `#1A0F24` / `#22152F`, padding 4.5rem arriba y abajo.

Reglas de diseño que Pau ya pidió:
- **Sin numeración** salvo secuencias reales (pasos del proceso, orden de la pedalera).
- **Música en orden cronológico**: Inicios → Colaboraciones (Mamma Soul, en guitarra) → Flores → La Yegua Negra → Aurea Solar → Lecturas performáticas (lo más reciente) → Covers → Pedales.
- Columnas con `isStackedOnMobile:false` solo para filas imagen 84px + texto. Nunca para 3–4
  columnas de texto (en el celular parte las palabras).
- Páginas usan la plantilla `page-no-title` y tienen `meta.advanced_seo_description`.

Bloques listos para copiar: ver [patterns.md](patterns.md).

## Cómo trabajar

1. **Editar una sección de una página:** `wpcom-page-sections-list` (con `context` edit por defecto)
   → `wpcom-page-sections-replace` / `insert` / `remove` con `expected_modified`, `expected_content_hash`
   y `expected_block_hash`. Cada escritura devuelve tokens nuevos: **encadénalos** al siguiente llamado
   sin volver a listar. Para borrar varias secciones, borra desde el índice más alto al más bajo.
2. **Reescribir una página entera:** `wpcom-mcp-pages-get` (context edit) → `wpcom-mcp-pages-update`.
3. **Header / footer:** `wpcom-template-parts-get` → `wpcom-template-parts-update` con `expected_content_hash`.
   IDs `pub/twentytwentyfour//header` y `pub/twentytwentyfour//footer`. Afecta todo el sitio.
4. **Menú:** navegación ID `27` (`wpcom-navigation-get` / `update`). Submenús con `core/navigation-submenu`;
   los colores de submenú vienen de `customOverlayBackgroundColor` del bloque navigation en el header.
5. **Entradas:** `wpcom-mcp-posts-create` con `categories` y
   `meta: {"_jetpack_dont_email_post_to_subs": true, "advanced_seo_description": "..."}`
   salvo que Pau pida enviarlas por correo. Antes de reintentar un llamado que falló, lista las entradas
   para no duplicar.
6. **Imágenes / logos:** generarlos en local (SVG → PNG con Playwright), luego `wpcom-media-upload`
   → `curl` con el comando entregado → `wpcom-media-create` con `upload_ref` y `sha256`.
7. **Verificar:** `wpcom-rendered-page-get` para revisar títulos, alt de imágenes y links.
8. Avisa a Pau en pocas palabras qué cambió y que recargue con Cmd+Shift+R.

## Contenido: reglas

- No inventes datos (precios, fechas, lugares, nombres). Si falta algo, pon un marcador
  ("Pronto", "Por anunciar") y pídeselo a Pau al final.
- Cuando escribas en la voz de Pau (entradas del Diario), avísale que lo revise.
- Respuestas a Pau: en español, cortas, con links directos a las páginas cambiadas
  y una lista breve de lo que falta que ella entregue.
