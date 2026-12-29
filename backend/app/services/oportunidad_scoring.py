"""
@brief Contiene la lógica de servicio definida en oportunidad_scoring.
@author Christopher Gedler
@version 1.0
"""
from decimal import Decimal

from app.schemas.oportunidad import (
    EvaluacionOportunidad,
    EvaluacionOportunidadResponse,
)


PUNTOS_PRESUPUESTO_ALTO = 40
PUNTOS_PRESUPUESTO_MEDIO = 30
PUNTOS_PRESUPUESTO_BASICO = 20
PUNTOS_TIPO_REFORMA = 15
PUNTOS_DESCRIPCION = 15
PUNTOS_PROYECTO_COMPLETO = 10
PUNTOS_URGENTE = 20


def evaluar_oportunidad(
    data: EvaluacionOportunidad,
) -> EvaluacionOportunidadResponse:
    """
    @brief Evalúa oportunidad.
    @param data Datos de entrada de la operación.
    @return Resultado de tipo EvaluacionOportunidadResponse.
    @author Christopher Gedler
    @version 1.0
    """
    puntuacion = 0
    presupuesto = data.presupuesto_estimado

    if presupuesto is not None:
        puntuacion += puntos_por_presupuesto(presupuesto)

    if data.tipo_reforma and data.tipo_reforma.strip():
        puntuacion += PUNTOS_TIPO_REFORMA

    descripcion = (data.descripcion or "").strip()
    texto = descripcion.lower()

    if len(descripcion) >= 30:
        puntuacion += PUNTOS_DESCRIPCION

    if any(
        palabra in texto
        for palabra in ("completa", "integral", "reforma total")
    ):
        puntuacion += PUNTOS_PROYECTO_COMPLETO

    if any(
        palabra in texto
        for palabra in (
            "urgente",
            "inmediato",
            "dos meses",
            "un mes",
            "este mes",
        )
    ):
        puntuacion += PUNTOS_URGENTE

    puntuacion = min(puntuacion, 100)

    if puntuacion >= 70:
        prioridad = "ALTA"
        estado = "CALIFICADA"
    elif puntuacion >= 40:
        prioridad = "MEDIA"
        estado = "CALIFICADA"
    else:
        prioridad = "BAJA"
        estado = "NUEVA"

    return EvaluacionOportunidadResponse(
        puntuacion=puntuacion,
        prioridad=prioridad,
        estado=estado,
    )


def puntos_por_presupuesto(presupuesto: Decimal) -> int:
    """
    @brief Implementa la operación puntos por presupuesto.
    @param presupuesto Presupuesto estimado utilizado para calcular la puntuación.
    @return Resultado de tipo int.
    @author Christopher Gedler
    @version 1.0
    """
    if presupuesto >= 40000:
        return PUNTOS_PRESUPUESTO_ALTO
    if presupuesto >= 20000:
        return PUNTOS_PRESUPUESTO_MEDIO
    if presupuesto >= 10000:
        return PUNTOS_PRESUPUESTO_BASICO
    if presupuesto > 0:
        return 10
    return 0
