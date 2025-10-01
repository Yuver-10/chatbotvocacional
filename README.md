# 🎓 Chatbot Vocacional

Un chatbot inteligente que utiliza Machine Learning para recomendar carreras universitarias basadas en los intereses, aptitudes y personalidad del usuario.

## ✨ Características

- **Recomendación inteligente de carreras:** Utiliza algoritmo de compatibilidad ponderado
- **Análisis de perfil completo:** Evalúa intereses, aptitudes y personalidad
- **Base de datos de carreras:** Incluye 8 carreras universitarias populares
- **API REST moderna:** Construida con FastAPI para alta performance
- **Documentación automática:** Swagger UI integrado en `/docs`
- **Validación de datos:** Esquemas Pydantic para validación robusta

## 🚀 Instalación y Uso

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2. Ejecutar la aplicación
```bash
python main.py
```

### 3. Acceder a la aplicación
- **API:** http://localhost:8000
- **Documentación automática:** http://localhost:8000/docs
- **Documentación alternativa:** http://localhost:8000/redoc

## 📚 Carreras Disponibles

1. **Ingeniería de Sistemas** - Tecnología y programación
2. **Medicina** - Salud y ciencias médicas
3. **Psicología** - Comportamiento humano
4. **Arquitectura** - Diseño y construcción
5. **Derecho** - Leyes y justicia
6. **Administración de Empresas** - Negocios y gestión
7. **Comunicación Social** - Medios y comunicación
8. **Ingeniería Industrial** - Procesos y optimización

## 🔗 Endpoints API

- `GET /` - Información general de la API
- `GET /carreras` - Obtener todas las carreras disponibles
- `POST /recomendar/` - **Endpoint principal** para recomendar carreras
- `GET /estadisticas` - Estadísticas del sistema
- `GET /carrera/{id}` - Obtener carrera específica por ID
- `GET /docs` - Documentación interactiva (Swagger UI)

## 📖 Documentación

Consulta el archivo `POSTMAN_DOCUMENTATION.md` para información detallada sobre:
- Estructura de requests y responses
- Ejemplos de uso para Postman
- Casos de prueba sugeridos
- Configuración de variables de entorno

## 🧪 Testing

### Documentación Interactiva
Visita http://localhost:8000/docs para probar la API directamente desde el navegador

### API con Postman
1. Importa la documentación desde `POSTMAN_DOCUMENTATION.md`
2. Configura la base URL: `http://localhost:8000`
3. Prueba los diferentes endpoints

### Ejemplo de Request
```json
POST /recomendar/
{
    "intereses": ["tecnología", "programación", "matemáticas"],
    "aptitudes": ["analítico", "lógico", "creativo"],
    "personalidad": ["introvertido", "metódico", "curioso"]
}
```

### Ejemplo de Response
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
        }
    ],
    "perfil_analizado": {
        "intereses": ["tecnología", "programación", "matemáticas"],
        "aptitudes": ["analítico", "lógico", "creativo"],
        "personalidad": ["introvertido", "metódico", "curioso"]
    }
}
```

## 🤖 Algoritmo de Compatibilidad

El sistema calcula la compatibilidad basándose en:
- **Intereses (40%)** - Coincidencia con intereses de la carrera
- **Aptitudes (35%)** - Coincidencia con aptitudes requeridas
- **Personalidad (25%)** - Coincidencia con rasgos de personalidad

**Niveles de compatibilidad:**
- 70%+ : Muy Alta
- 50-69% : Alta
- 30-49% : Media
- <30% : Baja

## 🔧 Tecnologías

- **FastAPI** - Framework web moderno y rápido
- **Pandas** - Manipulación de datos
- **Scikit-learn** - Machine Learning (Naive Bayes + TF-IDF)
- **Pydantic** - Validación de datos y esquemas
- **Uvicorn** - Servidor ASGI de alta performance

## 📊 Perfiles de Carreras

Cada carrera incluye información detallada:

| Carrera | Intereses | Aptitudes | Personalidad | Duración |
|---------|-----------|-----------|--------------|----------|
| Ingeniería de Sistemas | tecnología, programación, lógica | analítico, lógico, detallista | introvertido, metódico, curioso | 5 años |
| Medicina | salud, biología, ayudar | empático, analítico, dedicado | extrovertido, compasivo, responsable | 6 años |
| Psicología | comportamiento, mente, personas | empático, comunicativo, paciente | extrovertido, comprensivo, curioso | 5 años |

## 📝 Notas

- Esta es una implementación básica para fines educativos
- El sistema es escalable y puede agregarse más carreras fácilmente
- Ideal para proyectos de orientación vocacional en instituciones educativas
- Perfecto para ayudar a estudiantes a descubrir su vocación profesional

