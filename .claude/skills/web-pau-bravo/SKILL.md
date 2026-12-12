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

## Sistema de diseño (v2 "pedalera", desde dic 2026)

Concepto: cada oficio de Pau es un pedal de color. Lo atrevido está en esos bloques de color;
todo lo demás es sobrio. La v1 (Cardo + una palabra dorada en cursiva, etiquetas en MAYÚSCULAS,
tarjetas idénticas, flechas →) quedó descartada por genérica. Inicio ya usa la v2; el resto se migra.

| Uso | Color |
|---|---|
| Fondo base (noche violeta, del logo Aurea) | `#1E1640` |
| Fondo alterno | `#2A2057` |
| Líneas | `#4A3D85` |
| Texto | `#F6F2FF` |
| Texto secundario | `#CFC6EA` |
| Música (oro) | `#F2B544` |
| Desarrollo web (azul LMB-3) | `#2FA6D8` |
| Datos y prevención (verde OctaBass) | `#A3C94A` |

Sobre oro/azul/verde el texto va en `#1E1640`.

Tipografía:
- Títulos: Inter (`"fontFamily":"body"`), peso 800, `letterSpacing` -0.025em, lh 1.05, sentence case.
  H2: `clamp(1.9rem, 4vw, 2.8rem)`. Frases héroe: `clamp(2rem, 5vw, 3.4rem)`.
- Cardo solo para citas largas.
- Nada de: una sola palabra en otro color/cursiva, etiquetas en mayúsculas sobre títulos,
  "A · B · C", flechas → en links. Links y botones dicen la acción ("Escuchar a Flores").
- Radios: 12px bloques-pedal y fotos, 8px botones, 6px portadas. No píldoras.
- Lo didáctico va en bloques `core/details` (pregunta → respuesta al tocar).
- Listas de entradas: filas con línea inferior, no tarjetas.

Reglas de diseño que Pau ya pidió:
- **Sin numeración** (nada de 01, 02, 03 en secciones o proyectos).
- **Videos en grillas de 3 columnas**; si sobra un hueco, rellénalo con una tarjeta-link (borde punteado).
- **Música en orden cronológico**: Inicios → Colaboraciones (Mamma Soul, en guitarra) → Flores → La Yegua Negra → Aurea Solar → Lecturas performáticas (lo más reciente) → Covers → Pedales.
- Lo lúdico es bienvenido (pedales como tarjetas de colores con perillas y frases).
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
