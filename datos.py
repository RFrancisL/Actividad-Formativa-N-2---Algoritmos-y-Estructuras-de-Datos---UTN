# -*- coding: utf-8 -*-
"""
datos.py
--------
Simula la base de datos de MundialCollector usando estructuras de datos
en memoria (diccionarios de Python).

Decisión de diseño clave para la materia:
    Cada colección se guarda como  { clave_principal: registro }
    en lugar de una simple lista. Esto convierte la búsqueda por clave
    (la operación más frecuente: "traeme el ítem nro. 1042") en una
    operación de acceso directo, en vez de un recorrido secuencial.
    Es la misma idea que vimos en la justificación teórica: una clave
    numérica estable permite identificar y recuperar un registro de
    forma rápida e inequívoca.
"""

from datetime import date
from registros import Usuario, Categoria, ItemColeccion, Operacion


# ---------------------------------------------------------------------------
# 1) CATEGORIAS  { codigo_categoria: Categoria }
# ---------------------------------------------------------------------------
CATEGORIAS: dict[int, Categoria] = {
    1: Categoria(1, "Figurita", "Cromos autoadhesivos para álbumes oficiales", "🧩"),
    2: Categoria(2, "Álbum", "Álbumes de figuritas completos o incompletos", "📘"),
    3: Categoria(3, "Camiseta", "Camisetas oficiales y de reproducción", "👕"),
    4: Categoria(4, "Entrada", "Entradas y tickets históricos de partidos", "🎫"),
    5: Categoria(5, "Pelota oficial", "Pelotas oficiales de cada Mundial", "⚽"),
    6: Categoria(6, "Moneda", "Monedas conmemorativas oficiales", "🪙"),
    7: Categoria(7, "Estampilla", "Sellos postales conmemorativos", "✉️"),
    8: Categoria(8, "Afiche", "Pósters y afiches oficiales", "🖼️"),
    9: Categoria(9, "Autógrafo", "Objetos firmados por jugadores", "✍️"),
}

# ---------------------------------------------------------------------------
# 2) USUARIOS  { codigo_usuario: Usuario }
# ---------------------------------------------------------------------------
USUARIOS: dict[int, Usuario] = {
    1: Usuario(1, "lu_coleccion86", "Lucía Fernández", "lucia.fernandez@example.com", "Argentina", date(2023, 3, 14), 4.8, False),
    2: Usuario(2, "marco_retro", "Marco Bianchi", "marco.bianchi@example.com", "Italia", date(2022, 11, 2), 4.6, False),
    3: Usuario(3, "valedoalbum", "Valentina Sosa", "valentina.sosa@example.com", "Uruguay", date(2024, 1, 9), 4.9, False),
    4: Usuario(4, "kenji_panini", "Kenji Tanaka", "kenji.tanaka@example.com", "Japón", date(2021, 7, 30), 4.7, False),
    5: Usuario(5, "carlos_98", "Carlos Dubois", "carlos.dubois@example.com", "Francia", date(2023, 9, 18), 4.5, False),
    6: Usuario(6, "ana_admin", "Ana Restrepo", "ana.restrepo@example.com", "Colombia", date(2020, 5, 1), 5.0, True),
}

# ---------------------------------------------------------------------------
# 3) ITEMS DE COLECCIÓN  { codigo_item: ItemColeccion }
# ---------------------------------------------------------------------------
ITEMS: dict[int, ItemColeccion] = {
    101: ItemColeccion(
        101, "Figurita Maradona - México 1986", "Figurita Panini sin pegar, número 101.",
        1, 1986, "México", "Muy bueno", True, 45.00, True, 3, 1, date(2026, 5, 2), "D"),
    102: ItemColeccion(
        102, "Álbum completo Francia 1998", "Álbum Panini completo, todas las figuritas originales.",
        2, 1998, "Francia", "Bueno", True, 320.00, False, 1, 5, date(2026, 4, 18), "D"),
    103: ItemColeccion(
        103, "Camiseta titular Brasil 2014", "Camiseta oficial Nike, talle M, usada en entrenamiento.",
        3, 2014, "Brasil", "Nuevo", True, 180.00, True, 2, 2, date(2026, 5, 28), "D"),
    104: ItemColeccion(
        104, "Entrada final Uruguay 1930", "Entrada original de la primera final mundialista.",
        4, 1930, "Uruguay", "Para restaurar", True, 2500.00, False, 1, 3, date(2026, 3, 10), "D"),
    105: ItemColeccion(
        105, "Pelota oficial Telstar - México 1970", "Pelota Adidas Telstar Durlast original de época.",
        5, 1970, "México", "Bueno", True, 950.00, True, 1, 4, date(2026, 6, 1), "D"),
    106: ItemColeccion(
        106, "Moneda conmemorativa Qatar 2022", "Moneda oficial FIFA edición limitada, acuñación plateada.",
        6, 2022, "Qatar", "Nuevo", True, 60.00, True, 5, 6, date(2026, 5, 15), "D"),
    107: ItemColeccion(
        107, "Estampilla postal Inglaterra 1966", "Sello postal oficial emitido por Royal Mail.",
        7, 1966, "Inglaterra", "Muy bueno", True, 35.00, True, 10, 2, date(2026, 2, 22), "D"),
    108: ItemColeccion(
        108, "Afiche oficial España 1982", "Póster oficial ilustrado, formato 60x90 cm.",
        8, 1982, "España", "Bueno", True, 75.00, True, 2, 1, date(2026, 4, 3), "D"),
    109: ItemColeccion(
        109, "Autógrafo de Zinedine Zidane", "Foto 20x30 firmada con certificado de autenticidad.",
        9, 1998, "Francia", "Nuevo", True, 410.00, False, 1, 5, date(2026, 6, 10), "D"),
    110: ItemColeccion(
        110, "Figurita Pelé - Inglaterra 1966", "Figurita rara, esquina ligeramente gastada.",
        1, 1966, "Inglaterra", "Regular", True, 220.00, True, 1, 4, date(2026, 1, 30), "D"),
    111: ItemColeccion(
        111, "Camiseta Argentina 2022 firmada", "Réplica oficial firmada por dos jugadores del plantel.",
        3, 2022, "Qatar", "Muy bueno", False, 260.00, True, 1, 3, date(2026, 5, 20), "D"),
    112: ItemColeccion(
        112, "Pelota Jabulani - Sudáfrica 2010", "Pelota oficial Adidas, con leve desgaste de uso.",
        5, 2010, "Sudáfrica", "Bueno", True, 310.00, True, 1, 6, date(2026, 3, 27), "D"),
    113: ItemColeccion(
        113, "Álbum incompleto Rusia 2018", "Álbum Panini al 80%, faltan 42 figuritas.",
        2, 2018, "Rusia", "Regular", True, 40.00, True, 1, 4, date(2026, 6, 12), "D"),
    114: ItemColeccion(
        114, "Entrada cuartos de final Brasil 2014", "Entrada del partido Brasil vs Colombia, Fortaleza.",
        4, 2014, "Brasil", "Muy bueno", True, 150.00, True, 1, 2, date(2026, 2, 5), "D"),
    115: ItemColeccion(
        115, "Moneda Maradona homenaje 1986", "Acuñación conmemorativa no oficial, edición de fans.",
        6, 1986, "México", "Nuevo", False, 25.00, True, 8, 1, date(2026, 5, 9), "D"),
}

# ---------------------------------------------------------------------------
# 4) OPERACIONES (ventas e intercambios)  { codigo_operacion: Operacion }
# ---------------------------------------------------------------------------
OPERACIONES: dict[int, Operacion] = {
    9001: Operacion(9001, "I", 110, 107, 2, 4, date(2026, 6, 14), 0.0, "Completada"),
    9002: Operacion(9002, "V", 106, None, 3, 6, date(2026, 6, 15), 60.0, "Completada"),
    9003: Operacion(9003, "I", 113, 102, 5, 4, date(2026, 6, 16), 0.0, "Pendiente"),
    9004: Operacion(9004, "V", 109, None, 1, 5, date(2026, 6, 17), 410.0, "Completada"),
    9005: Operacion(9005, "V", 105, None, 6, 4, date(2026, 6, 18), 950.0, "Aceptada"),
}

# Próximo código disponible para nuevas publicaciones (simula un
# contador autoincremental, propio de la clave principal).
_PROXIMO_CODIGO_ITEM = max(ITEMS.keys()) + 1


# ---------------------------------------------------------------------------
# FUNCIONES DE ACCESO A LOS REGISTROS
# ---------------------------------------------------------------------------

def buscar_item_por_codigo(codigo: int) -> ItemColeccion | None:
    """Búsqueda por CLAVE PRINCIPAL: acceso directo O(1) al registro."""
    return ITEMS.get(codigo)


def obtener_usuario(codigo: int) -> Usuario | None:
    return USUARIOS.get(codigo)


def obtener_categoria(codigo: int) -> Categoria | None:
    return CATEGORIAS.get(codigo)


def listar_items_disponibles() -> list[ItemColeccion]:
    """Solo ítems con estado 'D' (Disponible)."""
    return [item for item in ITEMS.values() if item.estado == "D"]


def buscar_items_por_nombre(texto: str) -> list[ItemColeccion]:
    """
    Búsqueda secuencial por coincidencia parcial de texto.
    A diferencia de buscar_item_por_codigo, esta operación SÍ requiere
    recorrer la colección, porque el nombre no es clave y puede repetirse.
    """
    texto = texto.lower().strip()
    if not texto:
        return listar_items_disponibles()
    return [
        item for item in listar_items_disponibles()
        if texto in item.nombre.lower() or texto in item.descripcion.lower()
    ]


def filtrar_items(mundial_anio: int | None = None,
                   codigo_categoria: int | None = None,
                   estado_conservacion: str | None = None,
                   pais_vendedor: str | None = None,
                   texto_busqueda: str | None = None) -> list[ItemColeccion]:
    """Aplica de forma combinada los filtros típicos de un catálogo."""
    resultado = buscar_items_por_nombre(texto_busqueda) if texto_busqueda else listar_items_disponibles()

    if mundial_anio:
        resultado = [i for i in resultado if i.mundial_anio == mundial_anio]
    if codigo_categoria:
        resultado = [i for i in resultado if i.codigo_categoria == codigo_categoria]
    if estado_conservacion:
        resultado = [i for i in resultado if i.estado_conservacion == estado_conservacion]
    if pais_vendedor:
        resultado = [
            i for i in resultado
            if (obtener_usuario(i.codigo_vendedor) or Usuario(0, "", "", "", "", date.today(), 0.0)).pais == pais_vendedor
        ]
    return resultado


def dar_alta_item(item: ItemColeccion) -> int:
    """
    Alta de un nuevo registro: se le asigna una clave principal nueva
    y nunca usada (simulando un contador autoincremental), y se inserta
    en el diccionario ITEMS.
    """
    global _PROXIMO_CODIGO_ITEM
    item.codigo_item = _PROXIMO_CODIGO_ITEM
    ITEMS[item.codigo_item] = item
    _PROXIMO_CODIGO_ITEM += 1
    return item.codigo_item


def dar_baja_item(codigo: int) -> bool:
    """Baja lógica: no se borra el registro, se marca estado='B'."""
    item = ITEMS.get(codigo)
    if item is None:
        return False
    item.estado = "B"
    return True


def operaciones_recientes(cantidad: int = 5) -> list[Operacion]:
    return sorted(OPERACIONES.values(), key=lambda o: o.fecha_operacion, reverse=True)[:cantidad]


def paises_disponibles() -> list[str]:
    return sorted({u.pais for u in USUARIOS.values()})


def mundiales_disponibles() -> list[int]:
    return sorted({i.mundial_anio for i in ITEMS.values()})
