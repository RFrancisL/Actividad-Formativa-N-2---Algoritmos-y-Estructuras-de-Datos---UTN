# -*- coding: utf-8 -*-
"""
app.py
------
Aplicación Flask de MundialCollector.

Cada ruta se apoya directamente en las funciones de datos.py, que a su
vez operan sobre los registros definidos en registros.py. La intención
es que el recorrido sea transparente para un estudiante de la materia:

    Petición HTTP -> Ruta Flask -> Función sobre diccionario (clave) -> Registro -> Plantilla
"""

from dataclasses import fields
from flask import Flask, render_template, request, abort

import datos as db
from registros import ESTADOS_CONSERVACION

# En Vercel, los archivos estáticos NO se deben servir desde el
# static_folder por defecto de Flask ("static/"): la plataforma exige
# que vivan en una carpeta "public/" en la raíz del proyecto, servida
# directo por su CDN (sin pasar por la función Python).
#
# Apuntamos el static_folder de Flask a esa misma carpeta "public" y
# dejamos static_url_path="" para que las rutas generadas con
# url_for('static', filename=...) sean idénticas en desarrollo local
# (python app.py) y en producción (Vercel): /css/style.css, /js/main.js.
app = Flask(__name__, static_folder="public", static_url_path="")


def _describir_registro(obj):
    """
    Introspección de un registro: devuelve [(campo, tipo, valor), ...].
    Se usa en la ficha de producto para mostrar la 'radiografía' real
    del registro, tal como fue definido en registros.py.
    """
    if obj is None:
        return []
    return [(f.name, f.type, getattr(obj, f.name)) for f in fields(obj)]


def _armar_tarjeta(item):
    """Combina un ItemColeccion con su Categoria y su Usuario vendedor,
    listos para mostrarse en una tarjeta de catálogo."""
    return {
        "item": item,
        "categoria": db.obtener_categoria(item.codigo_categoria),
        "vendedor": db.obtener_usuario(item.codigo_vendedor),
    }


def _armar_actividad(operacion):
    return {
        "op": operacion,
        "item_ofrecido": db.buscar_item_por_codigo(operacion.codigo_item_ofrecido),
        "item_solicitado": db.buscar_item_por_codigo(operacion.codigo_item_solicitado)
                            if operacion.codigo_item_solicitado else None,
        "comprador": db.obtener_usuario(operacion.codigo_comprador),
        "vendedor": db.obtener_usuario(operacion.codigo_vendedor),
    }


@app.route("/")
def index():
    mundial = request.args.get("mundial", type=int)
    categoria = request.args.get("categoria", type=int)
    estado_cons = request.args.get("estado", type=str) or None
    pais = request.args.get("pais", type=str) or None
    busqueda = request.args.get("q", type=str) or ""

    items = db.filtrar_items(
        mundial_anio=mundial,
        codigo_categoria=categoria,
        estado_conservacion=estado_cons,
        pais_vendedor=pais,
        texto_busqueda=busqueda,
    )
    items.sort(key=lambda i: i.fecha_publicacion, reverse=True)
    tarjetas = [_armar_tarjeta(i) for i in items]
    actividad = [_armar_actividad(op) for op in db.operaciones_recientes(4)]

    return render_template(
        "index.html",
        tarjetas=tarjetas,
        categorias=db.CATEGORIAS,
        mundiales=db.mundiales_disponibles(),
        paises=db.paises_disponibles(),
        estados_conservacion=ESTADOS_CONSERVACION,
        actividad=actividad,
        total_piezas=len(db.ITEMS),
        total_usuarios=len(db.USUARIOS),
        filtros={
            "mundial": mundial, "categoria": categoria,
            "estado": estado_cons, "pais": pais, "q": busqueda,
        },
    )


@app.route("/producto/<int:codigo_item>")
def producto(codigo_item):
    # Búsqueda por CLAVE PRINCIPAL: acceso directo, no hace falta recorrer nada.
    item = db.buscar_item_por_codigo(codigo_item)
    if item is None or item.estado == "B":
        abort(404)

    categoria = db.obtener_categoria(item.codigo_categoria)
    vendedor = db.obtener_usuario(item.codigo_vendedor)

    return render_template(
        "producto.html",
        item=item,
        categoria=categoria,
        vendedor=vendedor,
        registro_item=_describir_registro(item),
        registro_vendedor=_describir_registro(vendedor),
        registro_categoria=_describir_registro(categoria),
    )


@app.errorhandler(404)
def no_encontrado(_e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
