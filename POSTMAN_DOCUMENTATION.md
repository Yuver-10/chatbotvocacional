# 📚 Documentación API - Chatbot Vocacional

## 🚀 Información General

**Base URL:** `http://localhost:8000`  
**Tipo:** REST API con FastAPI  
**Formato:** JSON  
**Documentación automática:** `http://localhost:8000/docs`  

---

## 🔗 Endpoints Disponibles

### 1. 🏠 Información General (GET)
**URL:** `http://localhost:8000/`  
**Método:** `GET`  
**Descripción:** Información básica de la API

**Respuesta:**
```json
{
    "mensaje": "Chatbot Vocacional - Orientación de Carreras",
    "version": "1.0.0",
    "endpoints": [
        "GET /",
        "GET /carreras",
        "POST /recomendar",
        "GET /estadisticas",
        "GET /docs"
    ]
}
```

---

### 2. 📚 Obtener Carreras (GET)
**URL:** `http://localhost:8000/carreras`  
**Método:** `GET`  
**Descripción:** Obtiene todas las carreras disponibles en el sistema

**Respuesta:**
```json
{
    "total_carreras": 8,
    "carreras": [
        {
            "nombre": "Ingeniería de Sistemas",
            "descripcion": "Desarrollo de software, sistemas informáticos y soluciones tecnológicas.",
            "duracion": "5 años",
            "campo_laboral": "Empresas de tecnología, startups, consultoras IT",
            "intereses": ["tecnología", "programación", "computadoras", "software", "lógica", "matemáticas", "innovación", "digital"],
            "aptitudes": ["analítico", "lógico", "detallista", "innovador", "resolutivo", "metódico"],
            "personalidad": ["introvertido", "metódico", "curioso", "paciente", "perfeccionista"]
        }
        // ... más carreras
    ]
}
```

---

### 3. 🎯 Recomendar Carreras (POST) - **ENDPOINT PRINCIPAL**
**URL:** `http://localhost:8000/recomendar/`  
**Método:** `POST`  
**Descripción:** Analiza el perfil del usuario y recomienda carreras compatibles

#### 📝 Request Body:
```json
{
    "intereses": ["tecnología", "programación", "matemáticas"],
    "aptitudes": ["analítico", "lógico", "creativo"],
    "personalidad": ["introvertido", "metódico", "curioso"]
}
```

#### 📋 Parámetros:
- `intereses` (array, requerido): Lista de intereses del usuario
- `aptitudes` (array, opcional): Lista de aptitudes del usuario
- `personalidad` (array, opcional): Lista de rasgos de personalidad

**⚠️ Nota:** Al menos uno de los tres campos debe estar presente.

#### ✅ Respuesta Exitosa (200):
```json
{
    "mensaje": "Basado en tu perfil, estas son las carreras que mejor se adaptan a ti:",
    "sugerencias": [
        {
            "carrera": "Ingeniería de Sistemas",
            "puntuacion": 85.5,
            "descripcion": "Desarrollo de software, sistemas informáticos y soluciones tecnológicas.",
            "duracion": "5 años",
            "campo_laboral": "Empresas de tecnología, startups, consultoras IT",
            "compatibilidad": "Muy Alta"
        },
        {
            "carrera": "Medicina",
            "puntuacion": 72.3,
            "descripcion": "Diagnóstico, tratamiento y prevención de enfermedades.",
            "duracion": "6 años",
            "campo_laboral": "Hospitales, clínicas, consultorios, investigación médica",
            "compatibilidad": "Alta"
        }
    ],
    "perfil_analizado": {
        "intereses": ["tecnología", "programación", "matemáticas"],
        "aptitudes": ["analítico", "lógico", "creativo"],
        "personalidad": ["introvertido", "metódico", "curioso"]
    }
}
```

#### ❌ Respuestas de Error:

**400 - Bad Request:**
```json
{
    "detail": "Debe proporcionar al menos intereses, aptitudes o personalidad"
}
```

---

### 4. 📊 Estadísticas (GET)
**URL:** `http://localhost:8000/estadisticas`  
**Método:** `GET`  
**Descripción:** Obtiene estadísticas del sistema de carreras

**Respuesta:**
```json
{
    "total_carreras": 8,
    "intereses_unicos": 45,
    "carreras_disponibles": [
        "Ingeniería de Sistemas",
        "Medicina",
        "Psicología",
        "Arquitectura",
        "Derecho",
        "Administración de Empresas",
        "Comunicación Social",
        "Ingeniería Industrial"
    ]
}
```

---

### 5. 🔍 Obtener Carrera por ID (GET)
**URL:** `http://localhost:8000/carrera/{carrera_id}`  
**Método:** `GET`  
**Descripción:** Obtiene una carrera específica por su ID

**Parámetros de URL:**
- `carrera_id` (int): ID de la carrera (0-7)

**Respuesta:**
```json
{
    "id": 0,
    "carrera": "Ingeniería de Sistemas",
    "descripcion": "Desarrollo de software, sistemas informáticos y soluciones tecnológicas.",
    "duracion": "5 años",
    "campo_laboral": "Empresas de tecnología, startups, consultoras IT",
    "intereses": ["tecnología", "programación", "computadoras", "software", "lógica", "matemáticas", "innovación", "digital"],
    "aptitudes": ["analítico", "lógico", "detallista", "innovador", "resolutivo", "metódico"],
    "personalidad": ["introvertido", "metódico", "curioso", "paciente", "perfeccionista"]
}
```

---

## 🧪 Ejemplos para Postman

### Ejemplo 1: Perfil tecnológico
```json
{
    "intereses": ["tecnología", "programación", "computadoras", "software"],
    "aptitudes": ["analítico", "lógico", "detallista"],
    "personalidad": ["introvertido", "metódico", "curioso"]
}
```

### Ejemplo 2: Perfil médico
```json
{
    "intereses": ["salud", "biología", "ayudar", "ciencia"],
    "aptitudes": ["empático", "analítico", "dedicado"],
    "personalidad": ["extrovertido", "compasivo", "responsable"]
}
```

### Ejemplo 3: Perfil creativo
```json
{
    "intereses": ["arte", "diseño", "creatividad", "música"],
    "aptitudes": ["creativo", "visual", "innovador"],
    "personalidad": ["artístico", "espontáneo", "expresivo"]
}
```

### Ejemplo 4: Perfil de negocios
```json
{
    "intereses": ["negocios", "liderazgo", "economía", "management"],
    "aptitudes": ["liderazgo", "organizacional", "comunicativo"],
    "personalidad": ["extrovertido", "confiado", "ambicioso"]
}
```

### Ejemplo 5: Solo con intereses
```json
{
    "intereses": ["justicia", "leyes", "argumentación", "sociedad"]
}
```

### Ejemplo 6: Perfil mixto
```json
{
    "intereses": ["comunicación", "medios", "creatividad", "marketing"],
    "aptitudes": ["comunicativo", "creativo", "adaptable"],
    "personalidad": ["extrovertido", "dinámico", "innovador"]
}
```

---

## 🔧 Configuración de Postman

### 1. Crear nueva colección:
- Nombre: "Chatbot Vocacional API"
- Descripción: "API para orientación vocacional y recomendación de carreras"

### 2. Configurar variables de entorno:
- `base_url`: `http://localhost:8000`

### 3. Headers comunes:
```
Content-Type: application/json
```

### 4. Importar la colección:
Puedes crear requests manualmente usando la información de arriba.

---

## 🎯 Casos de Prueba Sugeridos

1. **Test básico:** Llamar al endpoint `GET /`
2. **Obtener carreras:** Llamar al endpoint `GET /carreras`
3. **Recomendar carreras:** Probar diferentes perfiles de usuario
4. **Solo intereses:** Enviar únicamente el campo intereses
5. **Perfil completo:** Enviar intereses, aptitudes y personalidad
6. **Estadísticas:** Llamar al endpoint `GET /estadisticas`
7. **Carrera por ID:** Probar diferentes IDs (0-7)

---

## 🚀 Cómo ejecutar el servidor

1. Instalar dependencias:
```bash
pip install -r requirements.txt
```

2. Ejecutar la aplicación:
```bash
python main.py
```

3. El servidor estará disponible en: `http://localhost:8000`
4. Documentación automática: `http://localhost:8000/docs`

---

## 🎓 Carreras Disponibles

El sistema incluye 8 carreras universitarias con perfiles detallados:

1. **Ingeniería de Sistemas** - Tecnología y programación
2. **Medicina** - Salud y ciencias médicas
3. **Psicología** - Comportamiento humano
4. **Arquitectura** - Diseño y construcción
5. **Derecho** - Leyes y justicia
6. **Administración de Empresas** - Negocios y gestión
7. **Comunicación Social** - Medios y comunicación
8. **Ingeniería Industrial** - Procesos y optimización

---

## 📊 Sistema de Puntuación

El algoritmo calcula la compatibilidad basándose en:
- **Intereses (40%)** - Coincidencia con intereses de la carrera
- **Aptitudes (35%)** - Coincidencia con aptitudes requeridas
- **Personalidad (25%)** - Coincidencia con rasgos de personalidad

**Niveles de compatibilidad:**
- 70%+ : Muy Alta
- 50-69% : Alta
- 30-49% : Media
- <30% : Baja

---

## 📊 Tecnologías Utilizadas

- **FastAPI** - Framework web moderno y rápido
- **Pandas** - Manipulación de datos
- **Scikit-learn** - Machine Learning (Naive Bayes + TF-IDF)
- **Pydantic** - Validación de datos
- **Uvicorn** - Servidor ASGI

