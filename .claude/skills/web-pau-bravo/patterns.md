# Bloques listos para copiar (v3 "Blanco suizo")

Todo con estilos inline: en el plan gratis los estilos globales no se ven.
Cambia solo textos, links e IDs.

## 1. Sección estándar (título + texto)

Alterna `#FFFFFF` y `#F4F4F5` entre secciones seguidas. `contentSize` 860px para texto,
1100px para grillas.

```html
<!-- wp:group {"anchor":"ancla","align":"full","style":{"elements":{"link":{"color":{"text":"#4B3BFF"}}},"color":{"background":"#FFFFFF","text":"#111111"},"spacing":{"padding":{"top":"4.5rem","bottom":"4.5rem","left":"1.5rem","right":"1.5rem"},"margin":{"top":"0","bottom":"0"},"blockGap":"1rem"}},"layout":{"type":"constrained","contentSize":"860px"}} -->
<div id="ancla" class="wp-block-group alignfull has-text-color has-background has-link-color" style="color:#111111;background-color:#FFFFFF;margin-top:0;margin-bottom:0;padding-top:4.5rem;padding-right:1.5rem;padding-bottom:4.5rem;padding-left:1.5rem"><!-- wp:heading {"fontFamily":"body","style":{"typography":{"fontSize":"clamp(1.9rem, 4vw, 2.8rem)","fontWeight":"800","letterSpacing":"-0.035em","lineHeight":"1.05"}}} -->
<h2 class="wp-block-heading has-body-font-family" style="font-size:clamp(1.9rem, 4vw, 2.8rem);font-weight:800;letter-spacing:-0.035em;line-height:1.05">Título</h2>
<!-- /wp:heading -->

<!-- wp:paragraph {"style":{"color":{"text":"#52525B"},"typography":{"fontSize":"1.05rem","lineHeight":"1.7"}}} -->
<p class="has-text-color" style="color:#52525B;font-size:1.05rem;line-height:1.7">Texto.</p>
<!-- /wp:paragraph --></div>
<!-- /wp:group -->
```

H1 de página: igual que el H2 pero `"level":1`, `clamp(2.6rem, 7vw, 4.6rem)`, -0.04em, lh 1.

## 2. Pregunta que se abre (didáctico)

```html
<!-- wp:details {"style":{"border":{"bottom":{"color":"#E4E4E7","width":"1px","style":"solid"}},"spacing":{"padding":{"top":"1rem","bottom":"1rem"}},"typography":{"fontSize":"1.05rem","lineHeight":"1.6"}}} -->
<details class="wp-block-details" style="border-bottom-color:#E4E4E7;border-bottom-style:solid;border-bottom-width:1px;padding-top:1rem;padding-bottom:1rem;font-size:1.05rem;line-height:1.6"><summary>¿Pregunta?</summary><!-- wp:paragraph {"style":{"color":{"text":"#52525B"}}} -->
<p class="has-text-color" style="color:#52525B">Respuesta.</p>
<!-- /wp:paragraph --></details>
<!-- /wp:details -->
```

## 3. Columnas de servicios (línea superior, sin caja)

Repite la columna 3 o 4 veces dentro de `wp:columns` con `"blockGap":{"left":"2.5rem","top":"0"}`.

```html
<!-- wp:column {"style":{"border":{"top":{"color":"#111111","width":"2px","style":"solid"}},"spacing":{"padding":{"top":"1.25rem","bottom":"1.5rem"},"blockGap":"0.5rem"}}} -->
<div class="wp-block-column" style="border-top-color:#111111;border-top-style:solid;border-top-width:2px;padding-top:1.25rem;padding-bottom:1.5rem"><!-- wp:heading {"level":3,"fontFamily":"body","style":{"typography":{"fontSize":"1.35rem","fontWeight":"800","letterSpacing":"-0.025em"}}} -->
<h3 class="wp-block-heading has-body-font-family" style="font-size:1.35rem;font-weight:800;letter-spacing:-0.025em">Servicio</h3>
<!-- /wp:heading -->

<!-- wp:paragraph {"style":{"color":{"text":"#52525B"},"typography":{"lineHeight":"1.65"}}} -->
<p class="has-text-color" style="color:#52525B;line-height:1.65">Descripción.</p>
<!-- /wp:paragraph --></div>
<!-- /wp:column -->
```

## 4. Video de YouTube + leyenda (en una columna)

```html
<!-- wp:embed {"url":"https://www.youtube.com/watch?v=ID","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=ID
</div></figure>
<!-- /wp:embed -->

<!-- wp:paragraph {"style":{"spacing":{"margin":{"top":"0.75rem"}}}} -->
<p style="margin-top:0.75rem"><strong>Título</strong><br><span style="color:#52525B" class="has-inline-color">Dónde y cuándo.</span></p>
<!-- /wp:paragraph -->
```

## 5. Botones

```html
<!-- wp:buttons {"style":{"spacing":{"margin":{"top":"1.25rem"},"blockGap":"0.75rem"}}} -->
<div class="wp-block-buttons" style="margin-top:1.25rem"><!-- wp:button {"style":{"color":{"background":"#111111","text":"#FFFFFF"},"border":{"radius":"8px"},"typography":{"fontSize":"1rem","fontWeight":"700"},"spacing":{"padding":{"top":"0.85rem","bottom":"0.85rem","left":"1.5rem","right":"1.5rem"}}}} -->
<div class="wp-block-button"><a class="wp-block-button__link has-text-color has-background has-custom-font-size wp-element-button" href="/contacto-pau/#formulario" style="border-radius:8px;color:#FFFFFF;background-color:#111111;padding-top:0.85rem;padding-right:1.5rem;padding-bottom:0.85rem;padding-left:1.5rem;font-size:1rem;font-weight:700">Acción principal</a></div>
<!-- /wp:button -->

<!-- wp:button {"style":{"color":{"background":"#FFFFFF","text":"#111111"},"border":{"radius":"8px","width":"1px","color":"#111111"},"typography":{"fontSize":"1rem","fontWeight":"700"},"spacing":{"padding":{"top":"0.85rem","bottom":"0.85rem","left":"1.5rem","right":"1.5rem"}}}} -->
<div class="wp-block-button"><a class="wp-block-button__link has-text-color has-background has-border-color has-custom-font-size wp-element-button" href="#" style="border-color:#111111;border-width:1px;border-radius:8px;color:#111111;background-color:#FFFFFF;padding-top:0.85rem;padding-right:1.5rem;padding-bottom:0.85rem;padding-left:1.5rem;font-size:1rem;font-weight:700">Acción secundaria</a></div>
<!-- /wp:button --></div>
<!-- /wp:buttons -->
```

En sección `#F4F4F5`, el fondo del secundario va en `#F4F4F5`. En sección negra, invierte colores.

## 6. Lista de entradas (Diario o categoría)

```html
<!-- wp:query {"queryId":99,"query":{"perPage":4,"pages":0,"offset":0,"postType":"post","order":"desc","orderBy":"date","author":"","search":"","exclude":[],"sticky":"","inherit":false}} -->
<div class="wp-block-query"><!-- wp:post-template {"style":{"spacing":{"blockGap":"0"}},"layout":{"type":"default"}} -->
<!-- wp:group {"style":{"border":{"bottom":{"color":"#E4E4E7","width":"1px","style":"solid"}},"spacing":{"padding":{"top":"1.1rem","bottom":"1.1rem"},"blockGap":"1.5rem"}},"layout":{"type":"flex","flexWrap":"wrap","verticalAlignment":"center"}} -->
<div class="wp-block-group" style="border-bottom-color:#E4E4E7;border-bottom-style:solid;border-bottom-width:1px;padding-top:1.1rem;padding-bottom:1.1rem"><!-- wp:post-date {"format":"j M Y","style":{"color":{"text":"#52525B"},"typography":{"fontSize":"0.95rem"},"layout":{"selfStretch":"fixed","flexSize":"130px"}}} /-->

<!-- wp:post-title {"isLink":true,"fontFamily":"body","style":{"typography":{"fontSize":"1.2rem","fontWeight":"700","lineHeight":"1.3"}}} /--></div>
<!-- /wp:group -->
<!-- /wp:post-template --></div>
<!-- /wp:query -->
```

Para filtrar por categoría agrega `"taxQuery":{"category":[ID]}` dentro de `query`.

## 7. Fila de pedal (imagen 84px + texto)

Única excepción donde se usa `isStackedOnMobile:false`. Sin foto, reemplaza la imagen por un
grupo blanco de 84px con un símbolo en `#4B3BFF` (ver TremoLo en Aurea Solar).

```html
<!-- wp:columns {"verticalAlignment":"center","isStackedOnMobile":false,"style":{"border":{"bottom":{"color":"#E4E4E7","width":"1px","style":"solid"}},"spacing":{"padding":{"top":"0.9rem","bottom":"0.9rem"},"blockGap":{"left":"1.1rem"},"margin":{"top":"0","bottom":"0"}}}} -->
<div class="wp-block-columns are-vertically-aligned-center is-not-stacked-on-mobile" style="border-bottom-color:#E4E4E7;border-bottom-style:solid;border-bottom-width:1px;margin-top:0;margin-bottom:0;padding-top:0.9rem;padding-bottom:0.9rem"><!-- wp:column {"verticalAlignment":"center","width":"84px"} -->
<div class="wp-block-column is-vertically-aligned-center" style="flex-basis:84px"><!-- wp:image {"id":237,"aspectRatio":"1","scale":"contain","sizeSlug":"medium","linkDestination":"none","style":{"border":{"radius":"12px"},"color":{"background":"#FFFFFF"}}} -->
<figure class="wp-block-image size-medium has-custom-border"><img src="https://paubravo007.wordpress.com/wp-content/uploads/2026/12/boss-lmb-3-tienda.jpg?w=300" alt="Pedal compresor Boss LMB-3" class="wp-image-237" style="border-radius:12px;aspect-ratio:1;object-fit:contain;background:#FFFFFF"/></figure>
<!-- /wp:image --></div>
<!-- /wp:column -->

<!-- wp:column {"verticalAlignment":"center","style":{"spacing":{"blockGap":"0.15rem"}}} -->
<div class="wp-block-column is-vertically-aligned-center"><!-- wp:paragraph {"style":{"typography":{"fontWeight":"700"}}} -->
<p style="font-weight:700">Compresor: Boss LMB-3</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph {"style":{"color":{"text":"#52525B"},"typography":{"fontSize":"0.95rem"}}} -->
<p class="has-text-color" style="color:#52525B;font-size:0.95rem">Qué le hace a la nota.</p>
<!-- /wp:paragraph --></div>
<!-- /wp:column --></div>
<!-- /wp:columns -->
```

## 8. Cierre oscuro (CTA final)

Fondo `#111111`, texto blanco, párrafo `#D4D4D8`, botón blanco con texto `#111111`.
La banda de suscripción va en `#4B3BFF` con botón negro (`customButtonBackgroundColor` `#111111`,
`borderRadius` 8).
