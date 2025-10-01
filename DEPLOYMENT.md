# 🚀 Guía de Despliegue en Render

## 📋 Archivos Necesarios para Render

El proyecto ya incluye todos los archivos necesarios para el despliegue:

- `main.py` - Aplicación FastAPI principal
- `requirements.txt` - Dependencias de Python
- `render.yaml` - Configuración de Render (opcional)
- `start.sh` - Script de inicio (opcional)
- `POSTMAN_DOCUMENTATION.md` - Documentación de la API
- `README.md` - Documentación del proyecto

## 🔧 Pasos para Desplegar en Render

### 1. **Crear cuenta en Render**
- Ve a [render.com](https://render.com)
- Regístrate o inicia sesión
- Conecta tu cuenta de GitHub

### 2. **Subir el código a GitHub**
```bash
# Inicializar repositorio Git
git init
git add .
git commit -m "Initial commit: Chatbot Vocacional"

# Crear repositorio en GitHub y subir
git remote add origin https://github.com/tu-usuario/chatbot-vocacional.git
git push -u origin main
```

### 3. **Crear Web Service en Render**
1. En el dashboard de Render, haz clic en "New +"
2. Selecciona "Web Service"
3. Conecta tu repositorio de GitHub
4. Configura el servicio:

**Configuración básica:**
- **Name:** `chatbot-vocacional`
- **Environment:** `Python 3`
- **Region:** `Oregon (US West)`
- **Branch:** `main`
- **Root Directory:** (dejar vacío)
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`

### 4. **Variables de Entorno (Opcional)**
No se requieren variables de entorno adicionales para este proyecto.

### 5. **Desplegar**
- Haz clic en "Create Web Service"
- Render comenzará a construir y desplegar tu aplicación
- El proceso tomará 2-3 minutos

## 🌐 URLs de Acceso

Una vez desplegado, tendrás acceso a:

- **API principal:** `https://tu-app-name.onrender.com`
- **Documentación:** `https://tu-app-name.onrender.com/docs`
- **Documentación alternativa:** `https://tu-app-name.onrender.com/redoc`

## 🧪 Probar la API Desplegada

### Endpoint principal:
```bash
POST https://tu-app-name.onrender.com/recomendar/
Content-Type: application/json

{
    "intereses": ["tecnología", "programación", "matemáticas"],
    "aptitudes": ["analítico", "lógico", "creativo"],
    "personalidad": ["introvertido", "metódico", "curioso"]
}
```

### Otros endpoints:
- `GET https://tu-app-name.onrender.com/` - Información general
- `GET https://tu-app-name.onrender.com/carreras` - Ver todas las carreras
- `GET https://tu-app-name.onrender.com/estadisticas` - Estadísticas

## ⚠️ Notas Importantes

1. **Plan Gratuito:** Render tiene un plan gratuito con limitaciones:
   - La aplicación se "duerme" después de 15 minutos de inactividad
   - El primer request después del sleep puede tardar 30-60 segundos
   - Límite de 750 horas de uso por mes

2. **Logs:** Puedes ver los logs de la aplicación en el dashboard de Render

3. **Actualizaciones:** Cada push a la rama main desplegará automáticamente una nueva versión

## 🔧 Solución de Problemas

### Si la aplicación no inicia:
- Verifica que el `startCommand` sea correcto
- Revisa los logs en el dashboard de Render
- Asegúrate de que todas las dependencias estén en `requirements.txt`

### Si hay errores de importación:
- Verifica que todas las librerías estén en `requirements.txt`
- Asegúrate de que las versiones sean compatibles

## 📊 Monitoreo

Render proporciona métricas básicas en el dashboard:
- Uso de CPU y memoria
- Logs de la aplicación
- Estado del servicio
- Tiempo de respuesta

¡Tu chatbot vocacional estará disponible 24/7 en la nube!
