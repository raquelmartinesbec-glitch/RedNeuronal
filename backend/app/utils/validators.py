"""Validadores para datos de evaluaciones"""


class ValidationError(Exception):
    """Excepción personalizada para errores de validación"""
    pass


def validar_edad(edad):
    """Valida que la edad esté en el rango correcto (0-6 años)"""
    try:
        edad = int(edad)
        if edad < 0 or edad > 6:
            raise ValidationError("La edad debe estar entre 0 y 6 años")
        return edad
    except (ValueError, TypeError):
        raise ValidationError("La edad debe ser un número entero")


def validar_genero(genero):
    """Valida que el género sea válido"""
    generos_validos = ["Masculino", "Femenino"]
    if genero not in generos_validos:
        raise ValidationError(f"El género debe ser uno de: {', '.join(generos_validos)}")
    return genero


def validar_gestacion(gestacion):
    """Valida que el periodo de gestación sea válido"""
    gestaciones_validas = ["<8 meses", "8-9 meses"]
    if gestacion not in gestaciones_validas:
        raise ValidationError(f"La gestación debe ser una de: {', '.join(gestaciones_validas)}")
    return gestacion


def validar_nivel_socioeconomico(nivel):
    """Valida que el nivel socioeconómico sea válido"""
    niveles_validos = ["Bajo", "Medio", "Alto"]
    if nivel not in niveles_validos:
        raise ValidationError(f"El nivel socioeconómico debe ser uno de: {', '.join(niveles_validos)}")
    return nivel


def validar_puntaje_htks(puntaje):
    """Valida que el puntaje HTKS sea válido"""
    try:
        puntaje = int(puntaje)
        if puntaje < 0 or puntaje > 40:  # Asumiendo rango 0-40
            raise ValidationError("El puntaje HTKS debe estar entre 0 y 40")
        return puntaje
    except (ValueError, TypeError):
        raise ValidationError("El puntaje HTKS debe ser un número entero")


def validar_funcion_ejecutiva(valor, tipo):
    """Valida valores de funciones ejecutivas"""
    valores_validos = {
        "inhibicion": ["Baja", "Media", "Alta"],
        "flexibilidad": ["Baja", "Media", "Alta"],
        "memoria_trabajo": ["Muy baja", "Media", "Muy alta"]
    }
    
    if tipo not in valores_validos:
        raise ValidationError(f"Tipo de función ejecutiva no válido: {tipo}")
    
    if valor not in valores_validos[tipo]:
        raise ValidationError(
            f"El valor de {tipo} debe ser uno de: {', '.join(valores_validos[tipo])}"
        )
    return valor


def validar_evaluacion(data):
    """Valida todos los datos de una evaluación"""
    errores = []
    
    try:
        validar_edad(data.get('edad'))
    except ValidationError as e:
        errores.append(str(e))
    
    try:
        validar_genero(data.get('genero'))
    except ValidationError as e:
        errores.append(str(e))
    
    try:
        validar_gestacion(data.get('gestacion'))
    except ValidationError as e:
        errores.append(str(e))
    
    try:
        validar_nivel_socioeconomico(data.get('nivel_socioeconomico'))
    except ValidationError as e:
        errores.append(str(e))
    
    try:
        validar_puntaje_htks(data.get('puntaje_htks'))
    except ValidationError as e:
        errores.append(str(e))
    
    if errores:
        raise ValidationError("; ".join(errores))
    
    return True
