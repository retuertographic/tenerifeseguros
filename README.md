# Seguros en Tenerife para vivir e invertir — Retuerto y Asociados

Web nicho de Retuerto y Asociados, Correduría de Seguros, para dos públicos: **quien se muda a Tenerife** y **quien invierte o
tiene propiedades en la isla**. En español (raíz), inglés (`/en/`), alemán (`/de/`) y neerlandés de Bélgica (`/nl/`, `nl-BE`).
Misma estética que la web matriz ([retuertoyasociados.com](https://retuertoyasociados.com), repositorio `rya`).

## Qué es propio de esta web y qué enlaza a la matriz

- **Propio**: la portada, el blog y la página de gracias de cada idioma, y el pie (con los últimos artículos del blog).
- **Enlaza a la matriz**: el resto del menú, páginas legales, diccionario y fichas de seguros. En inglés, alemán y neerlandés
  los enlaces van a la versión inglesa de la matriz.

## Idiomas

- Textos comunes (menú, pie, botones, fechas) en `_data/idiomas.yml`; textos de cada portada y del índice del blog en
  `_data/portada/<idioma>.yml`. La maquetación es única: `_includes/portada.html` y `_includes/portada-blog.html`.
- `ref` en el front matter une las versiones de una misma página: genera `hreflang` y el selector de idioma. Si una página no
  está traducida, el selector lleva a la portada de ese idioma.
- Traducidos: los 6 artículos de inversores y propietarios y 4 de nuevos residentes. Los demás están solo en español.
- El formulario del CRM solo existe en español e inglés: en alemán y neerlandés se muestra el inglés.

## Blog: añadir o programar artículos

- Un archivo Markdown por artículo en `_actualidad/`, con nombre `AAAA-MM-DD-slug.md` y este front matter:

  ```yaml
  ---
  title: "Título para Google | Retuerto y Asociados"
  description: "Resumen de 1-2 frases."
  date: 2027-03-05            # día de publicación
  permalink: /blog/slug/
  imagen: "res-mudarte"     # foto de assets/img: <imagen>-400/800.webp y <imagen>-cab-768/1280/1920.webp
  imagen_alt: "Descripción de la foto"
  posicion: "50% 50%"         # encuadre de la foto de cabecera (opcional)
  titulo: "Título visible del artículo"
  # Opcionales:
  lang: "en"                  # es (por defecto), en, de o nl; el permalink empieza por /en/, /de/ o /nl/
  ref: "inv"                  # misma clave en todas las versiones del artículo
  categoria: "Inversores y propietarios"
  perfil: "propiedad"         # llamada final para inversores y propietarios
  ---
  ```
- Los artículos con fecha futura no se publican hasta su día (`future: false`): la tarea diaria
  `.github/workflows/publicar-articulos.yml` reconstruye la web cuando toca. La portada («Lo último en nuestro Blog»),
  el blog, el sitemap, `llms.txt` y el feed RSS se actualizan solos.
- Para enlazar a otro artículo: `{% include enlace.html a="slug" t="texto" %}` (si aún no está publicado, queda como texto).
- La categoría por defecto es «Nuevos residentes en Tenerife» y la plantilla es `_layouts/articulo.html` (cabecera con foto,
  fecha, botones de compartir y llamada a la acción).

## Imágenes

- Fotos de stock con licencia de Magnific (Freepik), reales (no generadas con IA) y distintas de las de la web
  matriz. Todas llevan el prefijo `res-` en `assets/img/`: tarjeta 16:10 (`-400`, `-800`) y cabecera 2,4:1
  (`-cab-768`, `-cab-1280`, `-cab-1920`), en WebP.
- Para regenerarlas, `herramientas/fotos.py` lleva el identificador
  de stock y el encuadre de cada foto: guardar los originales como `<nombre>.jpg` en una carpeta y ejecutar
  `python3 herramientas/fotos.py CARPETA assets/img /tmp/hoja-`.

## Calendario del blog

- 12 artículos publicados en el lanzamiento (21-12-2026) y 12 programados, uno cada 15 días
  (días 1 y 15 de cada mes, de enero a junio de 2027).
- 29-12-2026: 6 artículos para inversores y propietarios en español, y 10 artículos en cada uno de los otros tres idiomas.

## Publicación

- GitHub Pages (Deploy from a branch) con dominio propio: https://tenerifeseguros.com/ (archivo `CNAME`).
- DNS del dominio: registros A a 185.199.108.153, 185.199.109.153, 185.199.110.153 y 185.199.111.153
  (y AAAA 2606:50c0:8000::153 … 8003::153) y CNAME `www` → `retuertographic.github.io`.
- Probar en local: `jekyll build` (Jekyll 3.10, como GitHub Pages) o `bundle exec jekyll serve` con la gema `github-pages`.

## Medición (Tag Manager y Analytics)

- Tag Manager propio de esta web: `GTM-MPXT4JV3`, definido en `_config.yml` (`gtm`). Dentro lleva su Analytics
  (`G-8ND03YLXEY`) y los eventos `enviar_whatsapp`, `pedir_presupuesto`, `llamar` y `enviar_correo`.
- Tag Manager solo se carga cuando se aceptan las cookies: si se rechazan, no sale ningún dato hacia Google.
- `verificacion_google` y `verificacion_bing` (en `_config.yml`) no se borran: quitarlos anula la verificación en los buscadores.
- `assets/medicion.js` (igual en todas las webs) muestra el aviso de cookies, con Consent Mode v2 denegado por defecto, y envía
  estos eventos a `dataLayer`: `clic_whatsapp`, `clic_telefono`, `clic_correo`, `clic_ecliente` y `formulario_enviado`
  (y `solicitud_cita` donde hay citas), con los parámetros `web`, `idioma`, `pagina`, `ubicacion` y `pagina_origen`.
- Página de gracias (`gracias.html`, sin indexar): el envío solo se cuenta al llegar desde un formulario. El CRM debe redirigir
  a `https://retuertoyasociados.com/formulario-enviado.html`, que avisa a la web donde está el formulario.
- El pie es propio de esta web: la columna «Últimos artículos del blog» (`_includes/pie-blog.html`) se rellena sola.
