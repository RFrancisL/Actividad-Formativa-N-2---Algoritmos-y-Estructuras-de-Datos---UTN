# MundialCollector — Landing page (Flask) lista para Vercel

Implementación funcional de la propuesta de diseño de datos de
**MundialCollector**, el e-commerce de objetos de colección de los
Mundiales de Fútbol, pensada para la materia **Algoritmos y Estructuras
de Datos**.

El objetivo de este código no es ser un e-commerce productivo (no hay
login, pagos ni persistencia en disco), sino **mostrar el modelo de
registros funcionando de verdad**: una landing page navegable, con
catálogo, filtros, búsqueda y fichas de producto, construida directamente
sobre las estructuras de datos que se diseñaron en la etapa conceptual.

## Estructura del proyecto

```
mundialcollector/
├── app.py                  # Rutas Flask (controlador)
├── registros.py            # Los 4 registros como @dataclass
├── datos.py                 # "Base de datos" en memoria + funciones de consulta
├── templates/
│   ├── base.html            # Layout común (nav, footer, modal)
│   ├── index.html           # Landing page: hero, filtros, catálogo
│   ├── producto.html        # Ficha de detalle de un ítem
│   └── 404.html
├── public/                  # Archivos estáticos (CSS y JS)
│   ├── css/style.css
│   └── js/main.js
├── requirements.txt
├── .python-version          # fija la versión de Python en Vercel (3.12)
└── .gitignore
```

> **Por qué `public/` y no `static/`:** Vercel exige que los archivos
> estáticos de una app Flask vivan en una carpeta `public/` en la raíz
> del repo, porque los sirve directo desde su CDN sin pasar por la
> función Python. Por eso `app.py` apunta el `static_folder` de Flask a
> `"public"` con `static_url_path=""`: así `url_for('static', ...)`
> genera la misma URL (`/css/style.css`) tanto en desarrollo local como
> en producción.

## Cómo correrlo en local

```bash
cd mundialcollector
python3 -m venv .venv
source .venv/bin/activate        # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Abrí `http://127.0.0.1:5000` en el navegador. Si el puerto 5000 está
ocupado, Flask te avisa otro o podés forzarlo con `flask run -p 5001`.

## Cómo desplegarlo en Vercel

Vercel detecta automáticamente que es una app Flask (encuentra `Flask`
en `requirements.txt` y un `app.py` con una instancia `app` en la raíz),
así que **no hace falta `vercel.json` ni reorganizar nada en una carpeta
`/api`**. Dos caminos posibles:

### Opción A — Desde GitHub (recomendada)

1. Subí esta carpeta a un repositorio de GitHub (o GitLab/Bitbucket).
2. Entrá a [vercel.com](https://vercel.com) → **Add New… → Project** →
   importá ese repositorio.
3. Vercel va a reconocer el framework como **Flask** solo. No cambies
   nada en "Build & Output Settings": dejalo en blanco/automático.
4. Click en **Deploy**. En 1–2 minutos te da una URL pública
   (`https://tu-proyecto.vercel.app`).
5. Cada vez que hagas `git push`, Vercel vuelve a desplegar sola.

### Opción B — Desde la terminal, con la CLI de Vercel

```bash
npm i -g vercel        # si no la tenés instalada
cd mundialcollector
vercel login
vercel                 # despliegue de prueba (preview)
vercel --prod          # despliegue a producción
```

### Probarlo localmente tal como corre en Vercel (opcional)

```bash
vercel dev
```

Esto simula el entorno real de Vercel (incluida la forma en que sirve
`public/`) sin necesidad de desplegar.

## Cómo se corresponde el código con el diseño conceptual

| Diseño conceptual | Implementación |
|---|---|
| Registro `ItemColeccion`, con `codigoItem` como clave principal | `@dataclass ItemColeccion` en `registros.py`, guardado en `ITEMS: dict[int, ItemColeccion]` en `datos.py`, **indexado por su propia clave** |
| Registro `Usuario`, clave `codigoUsuario` | `@dataclass Usuario`, en `USUARIOS: dict[int, Usuario]` |
| Registro `Categoria`, clave `codigoCategoria` | `@dataclass Categoria`, en `CATEGORIAS: dict[int, Categoria]` |
| Registro `Operacion` (venta/intercambio), clave `codigoOperacion` | `@dataclass Operacion`, en `OPERACIONES: dict[int, Operacion]` |
| Relación Ítem → Usuario (clave foránea `codigoVendedor`) | `ItemColeccion.codigo_vendedor` se resuelve con `obtener_usuario(...)` |
| Relación Ítem → Categoría (clave foránea `codigoCategoria`) | `ItemColeccion.codigo_categoria` se resuelve con `obtener_categoria(...)` |
| Búsqueda directa por clave principal | `buscar_item_por_codigo(codigo)` → acceso directo al diccionario (no recorre nada), usado en la ruta `/producto/<codigo_item>` |
| Búsqueda por texto (no es clave, requiere recorrido) | `buscar_items_por_nombre(texto)` → recorre `ITEMS.values()` comparando subcadenas |
| Filtrado por Mundial / categoría / estado / país | `filtrar_items(...)` en `datos.py`, combinando condiciones sobre la colección |
| Alta de un nuevo ítem | `dar_alta_item(item)`: genera una clave nueva y nunca usada antes de insertar (simula el contador autoincremental) |
| Baja de un ítem | `dar_baja_item(codigo)`: **baja lógica**, cambia `estado = 'B'` en vez de eliminar el registro |
| Venta / intercambio | Ambas se modelan con el mismo registro `Operacion`, diferenciadas por `tipo_operacion` ('V' / 'I') |

### Un detalle pensado para la materia

En la ficha de cada producto (`/producto/<codigo>`) hay un botón
**"Ver registro en bruto"** que muestra, campo por campo, los valores
reales del objeto `ItemColeccion` (y de su `Usuario` y `Categoria`
relacionados) tal como están definidos en `registros.py`. La idea es
que se pueda comprobar, en código corriendo, que la página no "inventa"
los datos: los lee de la misma estructura de registros que se diseñó
en el documento conceptual.

## Limitaciones a propósito

Este proyecto es una **landing page de demostración**, no una
aplicación productiva:

- Los datos viven en memoria (diccionarios de Python) y se reinician
  cada vez que se reinicia el servidor (o cada nueva invocación de la
  función serverless en Vercel); no hay base de datos real ni archivos
  persistentes.
- Los botones "Comprar" y "Proponer intercambio" simulan la creación de
  un registro `Operacion` (lo muestran en un modal) pero no la guardan.
- No hay sistema de autenticación ni sesiones de usuario.

Estas limitaciones son intencionales: el foco del entregable es la
**coherencia entre el modelo de registros diseñado y su uso real en
una interfaz**, no construir un sistema de pagos.
