from flask import Blueprint, render_template, request, redirect, url_for, flash, send_file
from flask_login import login_required
from backend.app.models import EvaluacionHTKS, FuncionesEjecutivas, db
from backend.app.services.analytics import (
    calcular_media_general,
    calcular_media_por_genero,
    calcular_media_por_edad,
    calcular_media_por_nivel,
    calcular_resumen_nivel_fe
)
from backend.app.utils import (
    ValidationError,
    validar_evaluacion,
    exportar_a_csv,
    generar_nombre_archivo_export
)
import io
import logging

main_bp = Blueprint('main', __name__)
logger = logging.getLogger(__name__)


@main_bp.route("/")
@login_required
def index():
    """Página principal con dashboard de estadísticas (paginado)"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = 10
        
        pagination = EvaluacionHTKS.query.paginate(
            page=page, 
            per_page=per_page, 
            error_out=False
        )
        
        resumen_nivel_fe = calcular_resumen_nivel_fe()
        
        return render_template(
            "index.html",
            registros=pagination.items,
            pagination=pagination,
            media_general=calcular_media_general(),
            medias_genero=calcular_media_por_genero(),
            medias_edad=calcular_media_por_edad(),
            medias_nivel=calcular_media_por_nivel(),
            resumen_nivel_fe=resumen_nivel_fe
        )
    except Exception as e:
        logger.error(f"Error en index: {str(e)}")
        flash("Error al cargar el dashboard", "danger")
        return render_template("index.html", registros=[], pagination=None)


@main_bp.route("/evaluacion/nueva", methods=["GET", "POST"])
@login_required
def nueva_evaluacion():
    """Crear nueva evaluación"""
    if request.method == "POST":
        try:
            data = {
                'edad': request.form.get('edad'),
                'genero': request.form.get('genero'),
                'gestacion': request.form.get('gestacion'),
                'nivel_socioeconomico': request.form.get('nivel_socioeconomico'),
                'puntaje_htks': request.form.get('puntaje_htks')
            }
            
            # Validar datos
            validar_evaluacion(data)
            
            # Crear evaluación
            evaluacion = EvaluacionHTKS(
                edad=int(data['edad']),
                genero=data['genero'],
                gestacion=data['gestacion'],
                nivel_socioeconomico=data['nivel_socioeconomico'],
                puntaje_htks=int(data['puntaje_htks'])
            )
            
            db.session.add(evaluacion)
            
            # Agregar funciones ejecutivas si se proporcionan
            inhibicion = request.form.get('inhibicion')
            flexibilidad = request.form.get('flexibilidad')
            memoria_trabajo = request.form.get('memoria_trabajo')
            
            if inhibicion and flexibilidad and memoria_trabajo:
                fe = FuncionesEjecutivas(
                    evaluacion=evaluacion,
                    inhibicion=inhibicion,
                    flexibilidad=flexibilidad,
                    memoria_trabajo=memoria_trabajo
                )
                db.session.add(fe)
            
            db.session.commit()
            logger.info(f"Nueva evaluación creada: ID {evaluacion.id}")
            flash("Evaluación creada exitosamente", "success")
            return redirect(url_for('main.index'))
            
        except ValidationError as e:
            flash(f"Error de validación: {str(e)}", "danger")
        except Exception as e:
            db.session.rollback()
            logger.error(f"Error al crear evaluación: {str(e)}")
            flash("Error al crear la evaluación", "danger")
    
    return render_template("form_evaluacion.html", evaluacion=None)


@main_bp.route("/evaluacion/<int:id>/editar", methods=["GET", "POST"])
@login_required
def editar_evaluacion(id):
    """Editar evaluación existente"""
    evaluacion = EvaluacionHTKS.query.get_or_404(id)
    
    if request.method == "POST":
        try:
            data = {
                'edad': request.form.get('edad'),
                'genero': request.form.get('genero'),
                'gestacion': request.form.get('gestacion'),
                'nivel_socioeconomico': request.form.get('nivel_socioeconomico'),
                'puntaje_htks': request.form.get('puntaje_htks')
            }
            
            validar_evaluacion(data)
            
            evaluacion.edad = int(data['edad'])
            evaluacion.genero = data['genero']
            evaluacion.gestacion = data['gestacion']
            evaluacion.nivel_socioeconomico = data['nivel_socioeconomico']
            evaluacion.puntaje_htks = int(data['puntaje_htks'])
            
            # Actualizar funciones ejecutivas
            inhibicion = request.form.get('inhibicion')
            flexibilidad = request.form.get('flexibilidad')
            memoria_trabajo = request.form.get('memoria_trabajo')
            
            if inhibicion and flexibilidad and memoria_trabajo:
                if evaluacion.funciones_ejecutivas:
                    evaluacion.funciones_ejecutivas.inhibicion = inhibicion
                    evaluacion.funciones_ejecutivas.flexibilidad = flexibilidad
                    evaluacion.funciones_ejecutivas.memoria_trabajo = memoria_trabajo
                else:
                    fe = FuncionesEjecutivas(
                        evaluacion=evaluacion,
                        inhibicion=inhibicion,
                        flexibilidad=flexibilidad,
                        memoria_trabajo=memoria_trabajo
                    )
                    db.session.add(fe)
            
            db.session.commit()
            logger.info(f"Evaluación actualizada: ID {evaluacion.id}")
            flash("Evaluación actualizada exitosamente", "success")
            return redirect(url_for('main.index'))
            
        except ValidationError as e:
            flash(f"Error de validación: {str(e)}", "danger")
        except Exception as e:
            db.session.rollback()
            logger.error(f"Error al actualizar evaluación: {str(e)}")
            flash("Error al actualizar la evaluación", "danger")
    
    return render_template("form_evaluacion.html", evaluacion=evaluacion)


@main_bp.route("/evaluacion/<int:id>/eliminar", methods=["POST"])
@login_required
def eliminar_evaluacion(id):
    """Eliminar evaluación"""
    try:
        evaluacion = EvaluacionHTKS.query.get_or_404(id)
        db.session.delete(evaluacion)
        db.session.commit()
        logger.info(f"Evaluación eliminada: ID {id}")
        flash("Evaluación eliminada exitosamente", "success")
    except Exception as e:
        db.session.rollback()
        logger.error(f"Error al eliminar evaluación: {str(e)}")
        flash("Error al eliminar la evaluación", "danger")
    
    return redirect(url_for('main.index'))


@main_bp.route("/exportar")
@login_required
def exportar_datos():
    """Exportar datos a CSV"""
    try:
        registros = EvaluacionHTKS.query.all()
        csv_data = exportar_a_csv(registros)
        filename = generar_nombre_archivo_export('csv')
        
        return send_file(
            io.BytesIO(csv_data.encode('utf-8')),
            mimetype='text/csv',
            as_attachment=True,
            download_name=filename
        )
    except Exception as e:
        logger.error(f"Error al exportar datos: {str(e)}")
        flash("Error al exportar los datos", "danger")
        return redirect(url_for('main.index'))
