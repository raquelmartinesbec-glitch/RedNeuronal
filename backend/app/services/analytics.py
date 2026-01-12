import statistics
from backend.app.models import EvaluacionHTKS
from collections import Counter


def calcular_media_general():
    """Calcula la media general de los puntajes HTKS"""
    registros = EvaluacionHTKS.query.all()
    if not registros:
        return None
    puntajes = [r.puntaje_htks for r in registros]
    return round(statistics.mean(puntajes), 2)


def calcular_media_por_genero():
    """Calcula la media de puntajes HTKS por género"""
    registros = EvaluacionHTKS.query.all()
    resultados = {}
    for r in registros:
        resultados.setdefault(r.genero, []).append(r.puntaje_htks)
    return {g: round(statistics.mean(vals), 2) for g, vals in resultados.items()}


def calcular_media_por_edad():
    """Calcula la media de puntajes HTKS por edad"""
    registros = EvaluacionHTKS.query.all()
    resultados = {}
    for r in registros:
        resultados.setdefault(r.edad, []).append(r.puntaje_htks)
    return {edad: round(statistics.mean(vals), 2) for edad, vals in resultados.items()}


def calcular_media_por_nivel():
    """Calcula la media de puntajes HTKS por nivel socioeconómico"""
    registros = EvaluacionHTKS.query.all()
    resultados = {}
    for r in registros:
        resultados.setdefault(r.nivel_socioeconomico, []).append(r.puntaje_htks)
    return {nivel: round(statistics.mean(vals), 2) for nivel, vals in resultados.items()}


def calcular_resumen_nivel_fe():
    """Calcula resumen de funciones ejecutivas por nivel socioeconómico"""
    registros = EvaluacionHTKS.query.all()
    resumen = {}
    for nivel in ["Bajo", "Medio", "Alto"]:
        subset = [r for r in registros if r.nivel_socioeconomico == nivel and r.funciones_ejecutivas]
        if not subset:
            continue
        edad_promedio = sum(r.edad for r in subset) / len(subset)
        inhib = Counter([r.funciones_ejecutivas.inhibicion for r in subset]).most_common(1)[0][0]
        flex = Counter([r.funciones_ejecutivas.flexibilidad for r in subset]).most_common(1)[0][0]
        mem = Counter([r.funciones_ejecutivas.memoria_trabajo for r in subset]).most_common(1)[0][0]
        resumen[nivel] = {
            "edad_promedio": round(edad_promedio, 2),
            "inhibicion": inhib,
            "flexibilidad": flex,
            "memoria_trabajo": mem
        }
    return resumen
