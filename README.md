# Tangram Puzzle Digital · V1.0

**Un proyecto de Jenson Chambi.**

Juego educativo de tangram en español. Esta primera versión funciona exclusivamente en el navegador, sin registro, backend, base de datos, publicidad, servicios externos ni dependencias en ejecución.

## Empezar a jugar

Abre `index.html` en un navegador actualizado. Es un archivo HTML autónomo que contiene el estilo, motor geométrico, catálogo y lógica del juego. No requiere instalación ni conexión a Internet. Para una prueba local con un origen web estable (recomendado para guardar el progreso), ejecuta desde esta carpeta:

```sh
python -m http.server 8000
```

Luego abre `http://localhost:8000/` en tu navegador. No es un servidor de aplicación: solo sirve archivos estáticos.

### Controles

- Ratón o pantalla táctil: seleccionar y arrastrar una pieza.
- Botones: giro de 45° en ambos sentidos, giro fino de 15°, volteo del paralelogramo.
- Teclado: Tab para enfocar una pieza, flechas para moverla, Mayús+flechas para avanzar más rápido, Q/E para girar 45°, R/Mayús+R para girar 15°, F para voltear el paralelogramo y Enter para intentar el ajuste magnético.
- El ajuste magnético aproxima las piezas a una solución de referencia. Los triángulos del mismo tamaño son intercambiables. La validación compara áreas, por lo que no exige que los colores coincidan ni que cada pieza ocupe exactamente una posición predefinida.

### Modalidades

| Modo | Característica |
| --- | --- |
| Aprendizaje | Plantilla a colores y piezas de referencia. |
| Desafío | Silueta oscura, pistas opcionales y puntaje. |
| Experto | Silueta oscura sin pistas ni solución, tolerancia magnética más estricta. |
| Creativo | Tablero libre, sin cronómetro ni puntaje. |

Hay 24 figuras de la ficha original, reconstruidas vectorialmente con las siete piezas: cinco triángulos, un cuadrado y un paralelogramo. Los colores corresponden al tangram físico fotografiado. Algunas posiciones y contornos se ajustaron ligeramente para respetar la geometría matemática de las piezas. El catálogo asigna niveles de dificultad orientativos; no son el resultado de un estudio de usuarios.

### Puntaje y datos

- 1.000 puntos base por resolver la figura.
- Bonificación de rapidez: `max(0, 500 - 3 * segundos)`.
- 300 puntos adicionales si no se solicita ninguna pista.
- 500 puntos adicionales en modo experto.
- Cada pista resta 100 puntos, con un mínimo de 1 punto en una partida puntuable.
- Ver la solución completa convierte la partida en práctica y no cambia los puntajes.
- El mejor puntaje, mejor tiempo, número de partidas completadas y resultado más reciente se conservan por figura y modo en `localStorage`. El total es la suma de mejores puntajes de los tres modos puntuables. Se puede consultar, exportar CSV y borrar desde **Mi progreso**.
- El reloj comienza con la primera acción de juego (movimiento, giro, volteo o pista).

El almacenamiento es por navegador, perfil y origen web. No hay sincronización entre dispositivos, usuarios independientes ni ranking global. Los datos pueden perderse si se limpian los datos del sitio. Algunos navegadores restringen `localStorage` al abrir HTML directamente por `file://`; la aplicación sigue funcionando, pero puede guardar solo durante la sesión. Los puntajes locales no son seguros contra manipulación del cliente y no deben usarse para una competición oficial.

## Publicar gratuitamente con GitHub Pages

1. Crea un repositorio público en GitHub, por ejemplo `tangram-puzzle`, con la rama `main`.
2. Descomprime el ZIP y sube **su contenido** (no una carpeta que lo contenga) a la raíz del repositorio. Debe verse `index.html` directamente en la rama `main`.
3. Confirma los cambios en `main`.
4. Ve a **Settings → Pages → Build and deployment**.
5. Selecciona **Deploy from a branch**, rama **main**, carpeta **/ (root)** y pulsa **Save**.
6. Cuando termine el despliegue, GitHub Pages mostrará una dirección similar a `https://TU-USUARIO.github.io/tangram-puzzle/`.

El archivo `.nojekyll` indica a GitHub Pages que sirva los archivos directamente. No es necesario configurar secretos, instalar paquetes, usar Supabase ni contratar un dominio. La dirección de publicación real depende de tu usuario y repositorio; este paquete no crea ni publica un repositorio por sí solo.

Guía oficial: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

## Estructura y mantenimiento

```text
index.html             Aplicación autónoma lista para publicar
index.template.html    Estructura HTML editable
css/styles.css         Diseño y adaptación móvil
js/geometry.js         Piezas, transformaciones, intersección y validación
js/app.js              Interacción, modos, cronómetro, puntuación, datos
data/figures.js       24 soluciones exactas y contornos vectoriales
build.py               Genera index.html a partir de las fuentes
tests/build_figures.py Reconstrucción de las figuras (desarrollo)
tests/test_game.py     Pruebas de navegador (desarrollo)
docs/QA.md             Alcance de verificación
.nojekyll              Publicación estática
```

Tras modificar las fuentes, ejecuta `python build.py` y sube el nuevo `index.html`. Esta compilación solo necesita la biblioteca estándar de Python. La reconstrucción de geometrías usa NumPy, SciPy y Shapely; solo se requieren para regenerar el catálogo, no para jugar. El script de prueba requiere Playwright y Chromium. La lógica de datos está centralizada en funciones de lectura/escritura para facilitar una futura versión con autenticación y base de datos.

## Alcance de V1.0

Incluye juego individual, cuatro modos, 24 desafíos, encaje y validación geométrica, temporizador, puntuación y persistencia local. No incluye correo OTP, cuentas, backend, clasificación global, PWA instalada ni sincronización de partidas. Esas capacidades quedan fuera del alcance de esta primera versión.
