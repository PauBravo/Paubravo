# Bloques listos para copiar

Todo el estilo va inline (plan gratis). Cambia `ANCLA`, textos y URLs.

## 1. Sección estándar (etiqueta + título + texto)

```html
<!-- wp:group {"anchor":"ANCLA","align":"full","style":{"elements":{"link":{"color":{"text":"#E8B04B"}}},"color":{"background":"#0F0B1A","text":"#F2EEF7"},"spacing":{"padding":{"top":"5rem","bottom":"0","left":"1.5rem","right":"1.5rem"},"margin":{"top":"0","bottom":"0"},"blockGap":"1.25rem"}},"layout":{"type":"constrained","contentSize":"1100px"}} -->
<div id="ANCLA" class="wp-block-group alignfull has-text-color has-background has-link-color" style="color:#F2EEF7;background-color:#0F0B1A;margin-top:0;margin-bottom:0;padding-top:5rem;padding-right:1.5rem;padding-bottom:0;padding-left:1.5rem"><!-- wp:group {"style":{"border":{"top":{"color":"#3B1F6E","style":"solid","width":"1px"}},"spacing":{"padding":{"top":"4rem"},"blockGap":"1rem"}},"layout":{"type":"default"}} -->
<div class="wp-block-group" style="border-top-color:#3B1F6E;border-top-style:solid;border-top-width:1px;padding-top:4rem"><!-- wp:paragraph {"style":{"color":{"text":"#C9A8FF"},"typography":{"fontSize":"0.75rem","textTransform":"uppercase","letterSpacing":"0.35em"}}} -->
<p class="has-text-color" style="color:#C9A8FF;font-size:0.75rem;letter-spacing:0.35em;text-transform:uppercase">ETIQUETA</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"fontFamily":"heading","style":{"typography":{"fontSize":"clamp(2.4rem, 5.5vw, 3.8rem)","fontWeight":"400","letterSpacing":"0.04em","lineHeight":"1.05"}}} -->
<h2 class="wp-block-heading has-heading-font-family" style="font-size:clamp(2.4rem, 5.5vw, 3.8rem);font-weight:400;letter-spacing:0.04em;line-height:1.05">TÍTULO <span style="color:#E8B04B" class="has-inline-color">DORADO</span></h2>
<!-- /wp:heading -->

<!-- wp:paragraph {"style":{"color":{"text":"#A59FB3"},"typography":{"lineHeight":"1.8"}}} -->
<p class="has-text-color" style="color:#A59FB3;line-height:1.8">Texto introductorio.</p>
<!-- /wp:paragraph -->

<!-- AQUÍ VA LA GRILLA (patrón 2) -->
</div>
<!-- /wp:group --></div>
<!-- /wp:group -->
```

## 2. Grilla de 3 columnas

```html
<!-- wp:columns {"style":{"spacing":{"blockGap":{"left":"1.5rem","top":"2rem"},"margin":{"top":"2rem"}}}} -->
<div class="wp-block-columns" style="margin-top:2rem"><!-- wp:column -->
<div class="wp-block-column">CELDA 1</div>
<!-- /wp:column -->

<!-- wp:column -->
<div class="wp-block-column">CELDA 2</div>
<!-- /wp:column -->

<!-- wp:column -->
<div class="wp-block-column">CELDA 3</div>
<!-- /wp:column --></div>
<!-- /wp:columns -->
```

### Celda: video de YouTube + leyenda

```html
<!-- wp:embed {"url":"https://www.youtube.com/watch?v=ID","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=ID
</div></figure>
<!-- /wp:embed -->

<!-- wp:paragraph {"style":{"typography":{"fontSize":"0.9rem","lineHeight":"1.5"},"spacing":{"margin":{"top":"0.75rem"}}}} -->
<p style="margin-top:0.75rem;font-size:0.9rem;line-height:1.5">Título del video<br><span style="color:#A59FB3" class="has-inline-color">Subtítulo · lugar, fecha</span></p>
<!-- /wp:paragraph -->
```

### Celda: tarjeta-link (rellena huecos de la grilla)

```html
<!-- wp:group {"style":{"border":{"color":"#3B1F6E","style":"dashed","width":"1px"},"spacing":{"padding":{"top":"2rem","bottom":"2rem","left":"1.5rem","right":"1.5rem"},"blockGap":"0.6rem"},"dimensions":{"minHeight":"190px"}},"layout":{"type":"flex","orientation":"vertical","justifyContent":"center","verticalAlignment":"center"}} -->
<div class="wp-block-group has-border-color" style="border-color:#3B1F6E;border-style:dashed;border-width:1px;min-height:190px;padding-top:2rem;padding-right:1.5rem;padding-bottom:2rem;padding-left:1.5rem"><!-- wp:paragraph {"style":{"color":{"text":"#C9A8FF"},"typography":{"fontSize":"0.7rem","textTransform":"uppercase","letterSpacing":"0.35em"}}} -->
<p class="has-text-color" style="color:#C9A8FF;font-size:0.7rem;letter-spacing:0.35em;text-transform:uppercase">ETIQUETA</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph {"fontFamily":"heading","style":{"typography":{"fontSize":"1.5rem","lineHeight":"1.3"}}} -->
<p class="has-heading-font-family" style="font-size:1.5rem;line-height:1.3">Texto grande</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph {"style":{"typography":{"fontSize":"0.75rem","textTransform":"uppercase","letterSpacing":"0.3em"}}} -->
<p style="font-size:0.75rem;letter-spacing:0.3em;text-transform:uppercase"><a href="URL">Acción →</a></p>
<!-- /wp:paragraph --></div>
<!-- /wp:group -->
```

## 3. Tarjeta moderna redondeada (servicios, formulario)

```html
<!-- wp:group {"style":{"color":{"background":"#1A1033"},"border":{"radius":"20px","color":"#3B1F6E","width":"1px","style":"solid"},"spacing":{"padding":{"top":"2rem","bottom":"2rem","left":"2rem","right":"2rem"},"blockGap":"0.75rem"}},"layout":{"type":"default"}} -->
<div class="wp-block-group has-border-color has-background" style="border-color:#3B1F6E;border-style:solid;border-width:1px;border-radius:20px;background-color:#1A1033;padding-top:2rem;padding-right:2rem;padding-bottom:2rem;padding-left:2rem">CONTENIDO</div>
<!-- /wp:group -->
```

## 4. Botones

Dorado relleno (píldora):

```html
<!-- wp:button {"style":{"color":{"background":"#E8B04B","text":"#0F0B1A"},"border":{"radius":"999px"},"typography":{"fontSize":"0.78rem","textTransform":"uppercase","letterSpacing":"0.25em","fontWeight":"600"},"spacing":{"padding":{"top":"1rem","bottom":"1rem","left":"2rem","right":"2rem"}}}} -->
<div class="wp-block-button"><a class="wp-block-button__link has-text-color has-background wp-element-button" href="URL" style="border-radius:999px;color:#0F0B1A;background-color:#E8B04B;padding-top:1rem;padding-right:2rem;padding-bottom:1rem;padding-left:2rem;font-size:0.78rem;font-weight:600;letter-spacing:0.25em;text-transform:uppercase">Texto</a></div>
<!-- /wp:button -->
```

Contorno dorado (estilo sobrio, usado en Música/footer): `background #0F0B1A`, `text #E8B04B`,
`border 1px #E8B04B`, `radius 0px`, mayúsculas ls 0.3em. Va dentro de `<!-- wp:buttons -->`.

## 5. Grilla de entradas (Diario / categorías)

Query loop, 3 columnas: fecha lila → título Cardo → extracto gris con "Leer →".
La versión completa está en la página Diario (ID 222): cópiala con `wpcom-mcp-pages-get` (context edit)
y cambia `"categoryIds"` en `query.taxQuery` para filtrar por categoría.

## 6. Tarjeta de pedal (lúdica)

Grupo con `border.radius` 14px, fondo del color del pedal, fila de "● ● ●" como perillas,
nombre, función y una frase divertida en cursiva. Ejemplo vivo: sección `#equipo` de Música.
