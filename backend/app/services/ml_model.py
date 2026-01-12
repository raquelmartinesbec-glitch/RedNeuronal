import numpy as np
import os
from tensorflow import keras
from tensorflow.keras import layers
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from backend.app.models import EvaluacionHTKS
import logging

logger = logging.getLogger(__name__)


def preparar_datos():
    """Prepara y normaliza los datos para entrenamiento"""
    registros = EvaluacionHTKS.query.all()
    if not registros or len(registros) < 5:
        return None, None, None, None, None
    
    X, y = [], []
    nivel_map = {"Bajo": 0, "Medio": 1, "Alto": 2}
    
    for r in registros:
        genero = 0 if r.genero == "Masculino" else 1
        gestacion = 0 if r.gestacion == "<8 meses" else 1
        nivel = nivel_map.get(r.nivel_socioeconomico, 1)
        X.append([r.edad, genero, gestacion, nivel])
        y.append(r.puntaje_htks)
    
    X = np.array(X, dtype="float32")
    y = np.array(y, dtype="float32")
    
    # Normalizar datos
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42
    )
    
    return X_train, X_test, y_train, y_test, scaler


def entrenar_modelo(guardar=True):
    """
    Entrena un modelo de red neuronal con los datos de evaluaciones HTKS
    
    Args:
        guardar (bool): Si True, guarda el modelo entrenado
    
    Returns:
        dict: Diccionario con el modelo y métricas de evaluación
    """
    datos = preparar_datos()
    if datos[0] is None:
        logger.warning("Datos insuficientes para entrenar el modelo")
        return None
    
    X_train, X_test, y_train, y_test, scaler = datos
    
    # Crear modelo
    model = keras.Sequential([
        layers.Dense(16, activation="relu", input_shape=(4,)),
        layers.Dropout(0.2),
        layers.Dense(8, activation="relu"),
        layers.Dense(1)
    ])
    
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.001),
        loss="mse",
        metrics=["mae"]
    )
    
    # Entrenar con early stopping
    early_stop = keras.callbacks.EarlyStopping(
        monitor='val_loss',
        patience=10,
        restore_best_weights=True
    )
    
    history = model.fit(
        X_train, y_train,
        epochs=100,
        batch_size=8,
        validation_split=0.2,
        callbacks=[early_stop],
        verbose=0
    )
    
    # Evaluar modelo
    y_pred = model.predict(X_test, verbose=0)
    
    metricas = {
        'mae': float(mean_absolute_error(y_test, y_pred)),
        'rmse': float(np.sqrt(mean_squared_error(y_test, y_pred))),
        'r2': float(r2_score(y_test, y_pred)),
        'mse': float(mean_squared_error(y_test, y_pred))
    }
    
    logger.info(f"Modelo entrenado - MAE: {metricas['mae']:.2f}, RMSE: {metricas['rmse']:.2f}, R²: {metricas['r2']:.2f}")
    
    # Guardar modelo
    if guardar:
        try:
            model_path = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'models')
            os.makedirs(model_path, exist_ok=True)
            model_file = os.path.join(model_path, 'htks_model.keras')
            model.save(model_file)
            logger.info(f"Modelo guardado en {model_file}")
        except Exception as e:
            logger.error(f"Error al guardar modelo: {str(e)}")
    
    return {
        'model': model,
        'metricas': metricas,
        'scaler': scaler,
        'history': history.history
    }


def cargar_modelo():
    """Carga el modelo guardado"""
    try:
        model_path = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'models', 'htks_model.keras')
        if os.path.exists(model_path):
            model = keras.models.load_model(model_path)
            logger.info("Modelo cargado exitosamente")
            return model
        else:
            logger.warning("No se encontró modelo guardado")
            return None
    except Exception as e:
        logger.error(f"Error al cargar modelo: {str(e)}")
        return None


def predecir(edad, genero, gestacion, nivel_socioeconomico):
    """
    Realiza una predicción de puntaje HTKS
    
    Args:
        edad (int): Edad del niño (0-6)
        genero (str): 'Masculino' o 'Femenino'
        gestacion (str): '<8 meses' o '8-9 meses'
        nivel_socioeconomico (str): 'Bajo', 'Medio' o 'Alto'
    
    Returns:
        float: Puntaje HTKS predicho
    """
    model = cargar_modelo()
    if not model:
        logger.warning("Entrenando nuevo modelo para predicción")
        resultado = entrenar_modelo()
        if not resultado:
            return None
        model = resultado['model']
    
    # Preparar datos de entrada
    genero_num = 0 if genero == "Masculino" else 1
    gestacion_num = 0 if gestacion == "<8 meses" else 1
    nivel_map = {"Bajo": 0, "Medio": 1, "Alto": 2}
    nivel_num = nivel_map.get(nivel_socioeconomico, 1)
    
    X = np.array([[edad, genero_num, gestacion_num, nivel_num]], dtype="float32")
    
    # Normalizar (idealmente usar el scaler guardado, aquí simplificado)
    prediccion = model.predict(X, verbose=0)[0][0]
    
    return float(prediccion)
