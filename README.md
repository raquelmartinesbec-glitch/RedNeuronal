# Evaluación HTKS - Funciones Ejecutivas

Aplicación web para gestión y análisis de evaluaciones HTKS (Head-Toes-Knees-Shoulders) en niños de 0-6 años.

## 📋 Descripción

Esta aplicación permite:
- **Gestionar evaluaciones HTKS** con datos demográficos (edad, género, gestación, nivel socioeconómico)
- **CRUD completo** - Crear, leer, actualizar y eliminar evaluaciones
- **Analizar funciones ejecutivas** (inhibición, flexibilidad, memoria de trabajo)
- **Calcular estadísticas** (medias por género, edad, nivel socioeconómico)
- **Visualizaciones gráficas** con Chart.js (distribuciones y tendencias)
- **Entrenar modelos de ML** con red neuronal (Keras/TensorFlow) con métricas avanzadas
- **Exportar datos** a CSV
- **Paginación** de resultados
- **Autenticación de usuarios** con Flask-Login
- **Sistema de validación** robusto
- **Manejo de errores** y logging
- **Tests unitarios** con pytest

## 🏗️ Estructura del Proyecto

```
RedNeuronal_NEW/
├── backend/                    # Backend - Lógica de negocio
│   ├── app/
│   │   ├── __init__.py        # Factory de la aplicación Flask
│   │   ├── models/            # Modelos de base de datos
│   │   │   ├── __init__.py
│   │   │   ├── database.py    # Configuración SQLAlchemy
│   │   │   ├── evaluacion.py  # Modelo EvaluacionHTKS
│   │   │   ├── funciones_ejecutivas.py
│   │   │   ├── interaccion.py
│   │   │   └── user.py        # Modelo de usuario
│   │   ├── routes/            # Rutas/Endpoints
│   │   │   ├── main_routes.py # Rutas principales (CRUD)
│   │   │   └── auth_routes.py # Autenticación
│   │   ├── services/          # Servicios de negocio
│   │   │   ├── analytics.py   # Cálculos estadísticos
│   │   │   └── ml_model.py    # Red neuronal con métricas
│   │   └── utils/             # Utilidades
│   │       ├── validators.py  # Validación de datos
│   │       └── helpers.py     # Funciones auxiliares
│   ├── config.py              # Configuraciones (Dev, Prod, Test)
│   ├── create_db.py           # Script creación de BD
│   └── migrate_db.py          # Sistema de migraciones
├── frontend/                   # Frontend - Presentación
│   ├── static/                # CSS, JS, imágenes
│   │   ├── main.css
│   │   └── charts.js         # Gráficas con Chart.js
│   └── templates/             # Templates HTML
│       ├── index.html
│       ├── login.html
│       ├── form_evaluacion.html  # Formulario CRUD
│       └── errors/            # Páginas de error
│           ├── 404.html
│           └── 500.html
├── database/                   # Base de datos SQLite
│   └── FE.db
├── tests/                      # Tests unitarios
│   ├── test_models.py
│   ├── test_validators.py
│   └── test_routes.py
├── models/                     # Modelos ML guardados
├── run.py                     # Punto de entrada principal
├── requirements.txt           # Dependencias
├── .gitignore
└── README.md

```

## 🚀 Instalación y Uso

### 1. Clonar o descargar el proyecto
```bash
cd RedNeuronal_NEW
```

### 2. Crear y activar entorno virtual
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1  # Windows PowerShell
# o
.venv\Scripts\activate      # Windows CMD
# o
source .venv/bin/activate   # Linux/Mac
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Ejecutar la aplicación
```bash
python run.py
```

La aplicación estará disponible en `http://127.0.0.1:5000`

### 🔐 Credenciales por defecto
- **Usuario:** admin
- **Contraseña:** admin

## 📊 Tecnologías

### Backend
- **Flask 3.0** - Framework web
- **SQLAlchemy** - ORM para base de datos
- **Flask-Login** - Autenticación
- **Flask-Migrate** - Migraciones de BD
- **TensorFlow/Keras** - Machine Learning
- **scikit-learn** - Métricas y preprocesamiento ML

### Frontend
- **HTML5** - Estructura
- **CSS3** - Estilos (Poppins font)
- **Chart.js** - Visualizaciones gráficas
- **JavaScript** - Interactividad

### Base de datos
- **SQLite** - Almacenamiento local

### Testing
- **pytest** - Framework de testing
- **unittest** - Tests unitarios

## 🎯 Funcionalidades Principales

### Backend

#### CRUD Completo
- ✅ **Crear** nuevas evaluaciones con formulario validado
- 📖 **Leer** evaluaciones con paginación
- ✏️ **Actualizar** evaluaciones existentes
- 🗑️ **Eliminar** evaluaciones con confirmación

#### Validación de Datos
- Edad: 0-6 años
- Género: Masculino/Femenino
- Gestación: <8 meses / 8-9 meses
- Nivel socioeconómico: Bajo/Medio/Alto
- Puntaje HTKS: 0-40
- Funciones ejecutivas con valores predefinidos

#### Machine Learning Mejorado
- Train/test split (80/20)
- Normalización de datos con StandardScaler
- Early stopping para evitar overfitting
- Métricas: MAE, RMSE, R², MSE
- Guardado y carga de modelos (.keras)
- Función de predicción

#### Exportación
- Exportar todas las evaluaciones a CSV
- Incluye datos de funciones ejecutivas
- Nombre de archivo con timestamp

#### Sistema de Logging
- Logs de INFO, WARNING, ERROR
- Registro de operaciones CRUD
- Registro de errores de validación

#### Manejo de Errores
- Páginas personalizadas 404 y 500
- Flash messages para feedback
- Rollback automático de transacciones

### Frontend

#### Dashboard Interactivo
- Estadísticas generales
- Tablas paginadas
- Gráficas dinámicas con Chart.js:
  - Distribución por edad (gráfica de barras)
  - Distribución por género (gráfica circular)
  - Distribución por nivel socioeconómico (gráfica de dona)

#### Formularios
- Validación client-side y server-side
- Mensajes de error claros
- Autocompletado en edición

## 🧪 Testing

### Ejecutar todos los tests
```bash
# Con pytest
pytest

# Con coverage
pytest --cov=backend --cov-report=html
```

### Tests incluidos
- **test_models.py**: Tests de modelos de datos
- **test_validators.py**: Tests de validación
- **test_routes.py**: Tests de rutas y autenticación

## 🔄 Migraciones de Base de Datos

```bash
# Opción 1: Script interactivo
python backend/migrate_db.py

# Opción 2: Comandos manuales
flask db init          # Primera vez
flask db migrate -m "Descripción del cambio"
flask db upgrade       # Aplicar cambios
```

## 📝 Configuración

### Variables de entorno (opcional)
Crear archivo `.env`:
```env
FLASK_SECRET_KEY=tu-clave-secreta-aqui
FLASK_ENV=development
DATABASE_URL=sqlite:///database/FE.db
LOG_LEVEL=INFO
```

### Configuraciones disponibles
- `development`: Para desarrollo (DEBUG=True)
- `production`: Para producción (DEBUG=False, cookies seguras)
- `testing`: Para tests (BD en memoria)

## 🚀 Deployment

### Producción
1. Establecer variables de entorno
2. Cambiar SECRET_KEY
3. Usar base de datos robusta (PostgreSQL, MySQL)
4. Configurar HTTPS
5. Usar servidor WSGI (Gunicorn, uWSGI)

```bash
# Ejemplo con Gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 run:app
```

## 📈 Mejoras Implementadas

### Fase 1 - Esencial ✅
- ✅ CRUD completo para evaluaciones
- ✅ Validación robusta de datos
- ✅ Manejo de errores y logging
- ✅ ML mejorado (métricas, train/test split, guardado)

### Fase 2 - Funcionalidad ✅
- ✅ Gráficas visuales con Chart.js
- ✅ Exportación a CSV
- ✅ Paginación de resultados

### Fase 3 - Testing y Migraciones ✅
- ✅ Sistema de migraciones de BD
- ✅ Tests unitarios (models, validators, routes)

## 🤝 Contribuir

1. Fork el proyecto
2. Crear feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit cambios (`git commit -m 'Add AmazingFeature'`)
4. Push al branch (`git push origin feature/AmazingFeature`)
5. Abrir Pull Request

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 👥 Autores

Proyecto académico para análisis de evaluaciones HTKS y funciones ejecutivas en niños.

## 📞 Soporte

Para reportar bugs o solicitar features, por favor abre un issue en el repositorio.
