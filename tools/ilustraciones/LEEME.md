# Ilustraciones de anatomía (Orlpedia)

Generadas el 12-12-2026 a partir de las tres capturas que envió Alex (`original/`).
Formato final: **JPG** (calidad 88, 4:4:4, progresivo). Pesa menos que un PNG con paleta (unos 140-170 KB frente a 150-230 KB) y conserva bien el texto.

## Archivos (en `assets/img/`)

| Archivo | Qué es | Medidas | Peso |
|---|---|---|---|
| `anatomia-oido-es.jpg` | Oído, castellano (sin la banda «Rotación 01») | 964 × 812 | 149 KB |
| `anatomia-oido-en.jpg` | Oído, inglés británico | 964 × 812 | 153 KB |
| `anatomia-laringe-es.jpg` | Laringe, castellano | 928 × 866 | 140 KB |
| `anatomia-laringe-en.jpg` | Laringe, inglés | 928 × 866 | 147 KB |
| `anatomia-nariz-es.jpg` | Nariz, castellano («Cornet» corregido a «Cornete inferior») | 940 × 922 | 153 KB |
| `anatomia-nariz-en.jpg` | Nariz, inglés | 940 × 922 | 165 KB |
| `oido-es.svg` | Esquema animado del oído para la portada, castellano | viewBox 685 × 520 | 29 KB |
| `oido-en.svg` | Igual, inglés | viewBox 685 × 520 | 29 KB |
| `oido-es-fijo.svg` | Igual que `oido-es.svg`, sin animación | viewBox 685 × 520 | 29 KB |
| `oido-en-fijo.svg` | Igual que `oido-en.svg`, sin animación | viewBox 685 × 520 | 29 KB |

Las JPG: se recortó la banda turquesa superior (y el resto cortado en la de la nariz), se quitaron las flechas grises del carrusel de los bordes, y se amplió ×2 con LANCZOS y un ligero enfoque. En las EN cada texto se tapó con el color de fondo de su zona (o con un relleno suavizado sobre los degradados) y se reescribió con Inter (títulos en ExtraBold azul oscuro, rótulos en Medium gris muy oscuro).

Los SVG del oído tienen rótulos en texto SVG (no en imagen) y una animación discreta: ondas sonoras que avanzan por el conducto auditivo, un pulso en la membrana timpánica y un brillo suave en la cóclea. Con `prefers-reduced-motion: reduce` la animación se para y las ondas quedan quietas. Las versiones `-fijo` no tienen animación (para el botón «Detener animación», como en el `ojo-*-fijo.svg` de Oculopedia).

## Dónde va cada una

| Ilustración | Ficha del catálogo |
|---|---|
| `anatomia-oido-{es,en}.jpg` | `oido-nariz-y-garganta/anatomia-del-oido` |
| `anatomia-laringe-{es,en}.jpg` | `oido-nariz-y-garganta/anatomia-de-la-laringe` |
| `anatomia-nariz-{es,en}.jpg` | `oido-nariz-y-garganta/anatomia-de-la-nariz-y-los-senos-paranasales` |
| `oido-{es,en}.svg` y `oido-{es,en}-fijo.svg` | Portada ES / EN (el mismo uso que `ojo-*.svg` en Oculopedia: `img` con `data-still` apuntando a `-fijo`) |

## Créditos

- Las JPG de anatomía son ilustraciones propias de Alex, cedidas para Orlpedia.
- Esquema del oído: «Anatomy of the Human Ear.svg», de Lars Chittka y Axel Brockmann, en Wikimedia Commons (https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Human_Ear.svg), con licencia CC BY 2.5 (https://creativecommons.org/licenses/by/2.5/). Se cambiaron los rótulos y la tipografía y se añadió la animación. El crédito está en un comentario al principio de cada SVG y en `creditos.json`. Si se usa en la portada, hay que mostrar ese crédito en la web (pie de figura o página de créditos).

## Rótulos dudosos del original (se tradujeron tal cual en la versión EN)

- Oído: «Pabellón auricular» aparece dos veces. El rótulo de abajo señala el lóbulo; probablemente debía decir «Lóbulo».
- Oído: «Estribo» aparece dos veces. El rótulo de abajo parece señalar la caja timpánica (zona de la ventana redonda), no el estribo.
- Nariz: «Meato medio» aparece dos veces (2.º y 4.º rótulos de la lista izquierda). Con el orden superior → medio → cornete inferior → medio → inferior, el segundo «Meato medio» no cuadra.
- Nariz: «Cornet inferior» era una errata y se corrigió en las dos versiones («Cornete inferior» / «Inferior turbinate»). En la ES se aprovechó la «e» de la propia imagen para que no se note el arreglo.
- Laringe: no se encontraron erratas. «Cartílago cricoides» y «Tráquea» se repiten, pero es correcto porque son dos vistas.
