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

## Sistema de diseño (v3 "Blanco suizo", desde 12 dic 2026)

Pau pidió algo "moderno y minimalista" y eligió la propuesta B de `propuestas/propuestas-estilo.html`.
Todo el sitio (9 páginas, header y footer) ya está en v3. Las v1 (noche violeta + Cardo + palabra
dorada) y v2 ("pedalera" de colores) quedaron descartadas: no volver a ellas.

| Uso | Color |
|---|---|
| Fondo | `#FFFFFF` |
| Fondo alterno (secciones intercaladas, footer) | `#F4F4F5` |
| Texto | `#111111` |
| Texto secundario | `#52525B` |
| Líneas | `#E4E4E7` |
| Acento único (índigo eléctrico): links y banda de suscripción | `#4B3BFF` |
| Cierre oscuro (CTA final, Aurea en Música) | fondo `#111111`, texto `#FFFFFF`, secundario `#D4D4D8` |

Tipografía:
- Solo Inter (`"fontFamily":"body"`). Cardo ya no se usa, tampoco en citas (citas: Inter 600).
- H1: peso 800, `clamp(2.6rem, 7vw, 4.6rem)`, `letterSpacing` -0.04em, lh 1.
- H2: peso 800, `clamp(1.9rem, 4vw, 2.8rem)`, -0.035em, lh 1.05. H3: 1.2–1.35rem, 700–800.
- Sentence case siempre.
- Nada de: una sola palabra en otro color/cursiva, etiquetas en mayúsculas sobre títulos,
  "A · B · C", flechas → en links, emojis decorativos. Links y botones dicen la acción.
- Botones: primario negro `#111111` con texto blanco; secundario blanco con borde 1px `#111111`.
  Sobre fondo negro, al revés. Radio 8px. No píldoras.
- Radios: 12px fotos y cajas, 6px portadas de discos.
- Fotos de portada (cover) con overlay `#111111` al 60% y texto blanco.
- Lo didáctico va en bloques `core/details` con línea inferior `#E4E4E7`.
- Listas (entradas, fechas, proyectos, pedales): filas con línea, no tarjetas.
- Grupos de 3–4 servicios: columnas con línea superior 2px `#111111`, sin caja.
- Secciones alternan `#FFFFFF` / `#F4F4F5`, padding 4.5rem arriba y abajo.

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
