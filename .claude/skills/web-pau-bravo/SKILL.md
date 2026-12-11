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

## Sistema de diseño

Paleta (siempre estos valores):

| Uso | Color |
|---|---|
| Fondo principal (noche) | `#0F0B1A` |
| Fondo de tarjetas / secciones alternas | `#1A1033` |
| Texto | `#F2EEF7` |
| Etiquetas y detalles (lila) | `#C9A8FF` |
| Destacado, links, botones (dorado) | `#E8B04B` |
| Líneas y bordes (violeta) | `#3B1F6E` |
| Texto secundario (gris) | `#A59FB3` |

Tipografía:
- Títulos y frases destacadas: `"fontFamily":"heading"` (Cardo, serif) → clase `has-heading-font-family`, peso 400.
- Texto: Inter (por defecto del tema).
- Etiqueta sobre títulos: 0.75rem, MAYÚSCULAS, `letterSpacing` 0.35em, color lila.
- H2 de sección: `clamp(2.4rem, 5.5vw, 3.8rem)`, ls 0.04em, lh 1.05; una palabra en dorado con `<span style="color:#E8B04B" class="has-inline-color">`.
- Links tipo CTA: 0.75rem, mayúsculas, ls 0.3em, terminan en "→".

Reglas de diseño que Pau ya pidió:
- **Sin numeración** (nada de 01, 02, 03 en secciones o proyectos).
- **Videos en grillas de 3 columnas**; si sobra un hueco, rellénalo con una tarjeta-link (borde punteado).
- **Música en orden cronológico**: Inicios → Colaboraciones (Mamma Soul, en guitarra) → Flores → La Yegua Negra → Aurea Solar → Lecturas performáticas (lo más reciente) → Covers → Pedales.
- Lo lúdico es bienvenido (pedales como tarjetas de colores con perillas y frases).
- Estilo moderno: bordes redondeados (20–28px) en tarjetas de Contacto, botones píldora (`999px`).
- Páginas usan la plantilla `page-no-title` y tienen `meta.advanced_seo_description`.

Bloques listos para copiar (sección, grilla de 3 videos, tarjeta-link, tarjeta redondeada,
botones, grilla de entradas del Diario): ver [patterns.md](patterns.md).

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
