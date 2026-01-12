"""Funciones auxiliares y helpers"""
import csv
import io
from datetime import datetime


def exportar_a_csv(registros):
    """Exporta registros a formato CSV"""
    output = io.StringIO()
    writer = csv.writer(output)
    
    # Encabezados
    writer.writerow([
        'ID', 'Edad', 'Género', 'Gestación', 'Nivel Socioeconómico', 
        'Puntaje HTKS', 'Inhibición', 'Flexibilidad', 'Memoria de Trabajo'
    ])
    
    # Datos
    for r in registros:
        writer.writerow([
            r.id,
            r.edad,
            r.genero,
            r.gestacion,
            r.nivel_socioeconomico,
            r.puntaje_htks,
            r.funciones_ejecutivas.inhibicion if r.funciones_ejecutivas else 'N/A',
            r.funciones_ejecutivas.flexibilidad if r.funciones_ejecutivas else 'N/A',
            r.funciones_ejecutivas.memoria_trabajo if r.funciones_ejecutivas else 'N/A'
        ])
    
    output.seek(0)
    return output.getvalue()


def generar_nombre_archivo_export(formato='csv'):
    """Genera nombre de archivo para exportación con timestamp"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    return f'evaluaciones_htks_{timestamp}.{formato}'
