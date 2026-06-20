# -*- coding: utf-8 -*-
"""
registros.py
-------------
Aqui se definen los REGISTROS del e-commerce MundialCollector, tal como
fueron diseñados en la etapa de modelado conceptual (materia: Algoritmos
y Estructuras de Datos).

Cada @dataclass representa un registro: una estructura compuesta por
campos de distinto tipo de dato (entero, real, cadena, caracter, logico
y fecha) que se manejan como una unidad.

Convenciones:
- El primer campo de cada registro es siempre su CLAVE PRINCIPAL.
- Las claves son enteros generados por el sistema (no texto), por ser
  unicas, estables y eficientes de comparar (ver justificacion en el
  documento de diseño).
- Los campos que referencian la clave de otro registro (ej:
  codigo_vendedor dentro de ItemColeccion) son CLAVES FORANEAS: el
  mecanismo que usamos para relacionar registros entre si.
"""

from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class Usuario:
    """Registro Usuario. Representa a un coleccionista/comprador/vendedor."""
    codigo_usuario: int          # CLAVE PRINCIPAL (entero)
    nombre_usuario: str          # cadena - alias visible en la plataforma
    nombre_completo: str         # cadena
    email: str                   # cadena
    pais: str                    # cadena
    fecha_registro: date         # fecha
    calificacion_promedio: float  # real (0.0 a 5.0)
    es_administrador: bool = False  # logico


@dataclass
class Categoria:
    """Registro Categoria. Normaliza el tipo de objeto de colección."""
    codigo_categoria: int        # CLAVE PRINCIPAL (entero)
    nombre_categoria: str        # cadena (Figurita, Camiseta, Entrada, etc.)
    descripcion_categoria: str   # cadena
    icono: str = "🏆"            # cadena (atributo visual, no forma parte
                                  # del modelo academico original; se agrega
                                  # solo para fines de presentacion en la UI)


@dataclass
class ItemColeccion:
    """
    Registro principal del sistema. Representa un objeto de colección
    publicado por un usuario (figurita, álbum, camiseta, entrada,
    pelota oficial, moneda, estampilla, afiche, autógrafo, etc.).
    """
    codigo_item: int                  # CLAVE PRINCIPAL (entero, autogenerado)
    nombre: str                       # cadena
    descripcion: str                  # cadena
    codigo_categoria: int             # clave foránea -> Categoria
    mundial_anio: int                 # entero (1930, 1986, 2014, 2022...)
    mundial_sede: str                 # cadena (país/sede del Mundial)
    estado_conservacion: str          # cadena categórica
    es_original: bool                 # lógico
    precio: float                     # real
    disponible_para_intercambio: bool  # lógico
    cantidad_disponible: int          # entero
    codigo_vendedor: int              # clave foránea -> Usuario
    fecha_publicacion: date           # fecha
    estado: str                       # carácter/cadena corta: 'D','V','R','B'
    imagen_url: Optional[str] = None  # cadena (opcional)


@dataclass
class Operacion:
    """
    Registro que modela tanto una VENTA como un INTERCAMBIO, según el
    valor de 'tipo_operacion'. Es el puente entre dos Usuarios y uno o
    dos ItemColeccion.
    """
    codigo_operacion: int             # CLAVE PRINCIPAL (entero)
    tipo_operacion: str               # carácter: 'V' (venta) | 'I' (intercambio)
    codigo_item_ofrecido: int         # clave foránea -> ItemColeccion
    codigo_item_solicitado: Optional[int]  # clave foránea -> ItemColeccion (solo intercambio)
    codigo_comprador: int             # clave foránea -> Usuario
    codigo_vendedor: int              # clave foránea -> Usuario
    fecha_operacion: date             # fecha
    monto_total: float                # real
    estado_operacion: str             # cadena: Pendiente/Aceptada/Rechazada/Completada


# Estados válidos de conservación, usados para los filtros de la UI.
ESTADOS_CONSERVACION = ["Nuevo", "Muy bueno", "Bueno", "Regular", "Para restaurar"]

# Estados válidos de una publicación (ItemColeccion.estado)
ESTADOS_PUBLICACION = {
    "D": "Disponible",
    "R": "Reservado",
    "V": "Vendido",
    "B": "De baja",
}
