from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from typing import List, Optional

# 1. Crear FastAPI
app = FastAPI(
    title="Chatbot Vocacional",
    description="API para orientación vocacional que recomienda carreras basadas en intereses del usuario",
    version="1.0.0"
)

# Configurar CORS para permitir requests desde el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Base de datos de carreras con sus características
CARRERAS = {
    "Ingeniería de Sistemas": {
        "intereses": ["tecnología", "programación", "computadoras", "software", "lógica", "matemáticas", "innovación", "digital"],
        "aptitudes": ["analítico", "lógico", "detallista", "innovador", "resolutivo", "metódico"],
        "personalidad": ["introvertido", "metódico", "curioso", "paciente", "perfeccionista"],
        "descripcion": "Desarrollo de software, sistemas informáticos y soluciones tecnológicas.",
        "duracion": "5 años",
        "campo_laboral": "Empresas de tecnología, startups, consultoras IT"
    },
    "Medicina": {
        "intereses": ["salud", "biología", "ayudar", "ciencia", "anatomía", "personas", "investigación", "vida"],
        "aptitudes": ["comprensivo", "dedicado", "analítico", "empático", "responsable", "disciplinado"],
        "personalidad": ["extrovertido", "compasivo", "responsable", "disciplinado", "altruista"],
        "descripcion": "Diagnóstico, tratamiento y prevención de enfermedades.",
        "duracion": "6 años",
        "campo_laboral": "Hospitales, clínicas, consultorios, investigación médica"
    },
    "Psicología": {
        "intereses": ["comportamiento", "mente", "personas", "ayudar", "emociones", "relaciones", "terapia", "bienestar"],
        "aptitudes": ["empático", "comunicativo", "analítico", "paciente", "intuitivo", "escucha"],
        "personalidad": ["extrovertido", "comprensivo", "curioso", "tolerante", "sensible"],
        "descripcion": "Estudio del comportamiento humano y procesos mentales.",
        "duracion": "5 años",
        "campo_laboral": "Consultorios, hospitales, empresas, instituciones educativas"
    },
    "Arquitectura": {
        "intereses": ["diseño", "construcción", "arte", "espacios", "creatividad", "planificación", "dibujo", "urbanismo"],
        "aptitudes": ["creativo", "visual", "detallista", "innovador", "espacial", "artístico"],
        "personalidad": ["artístico", "metódico", "visionario", "perfeccionista", "innovador"],
        "descripcion": "Diseño de edificios y espacios arquitectónicos.",
        "duracion": "5 años",
        "campo_laboral": "Estudios de arquitectura, constructoras, urbanismo"
    },
    "Derecho": {
        "intereses": ["justicia", "leyes", "argumentación", "sociedad", "ética", "debate", "política", "defensa"],
        "aptitudes": ["analítico", "comunicativo", "persuasivo", "lógico", "argumentativo", "crítico"],
        "personalidad": ["extrovertido", "confiado", "disciplinado", "persistente", "justo"],
        "descripcion": "Aplicación y estudio de las leyes y sistemas jurídicos.",
        "duracion": "5 años",
        "campo_laboral": "Bufetes, tribunales, empresas, sector público"
    },
    "Administración de Empresas": {
        "intereses": ["negocios", "liderazgo", "organización", "estrategia", "economía", "management", "ventas", "finanzas"],
        "aptitudes": ["liderazgo", "organizacional", "comunicativo", "estratégico", "emprendedor", "analítico"],
        "personalidad": ["extrovertido", "confiado", "ambicioso", "adaptable", "decisivo"],
        "descripcion": "Gestión y administración de organizaciones y empresas.",
        "duracion": "4 años",
        "campo_laboral": "Empresas, consultoras, emprendimiento, sector financiero"
    },
    "Comunicación Social": {
        "intereses": ["medios", "comunicación", "periodismo", "redes sociales", "creatividad", "información", "marketing", "publicidad"],
        "aptitudes": ["comunicativo", "creativo", "adaptable", "curioso", "expresivo", "versátil"],
        "personalidad": ["extrovertido", "dinámico", "innovador", "sociable", "expresivo"],
        "descripcion": "Creación y difusión de contenido en diversos medios.",
        "duracion": "4 años",
        "campo_laboral": "Medios de comunicación, agencias, marketing digital"
    },
    "Ingeniería Industrial": {
        "intereses": ["procesos", "eficiencia", "optimización", "producción", "calidad", "organización", "logística", "manufactura"],
        "aptitudes": ["analítico", "organizacional", "metódico", "innovador", "eficiente", "lógico"],
        "personalidad": ["metódico", "detallista", "eficiente", "pragmático", "sistemático"],
        "descripcion": "Optimización de procesos industriales y de producción.",
        "duracion": "5 años",
        "campo_laboral": "Industrias, consultoras, empresas manufactureras"
    }
}

# 3. Preparar datos para el modelo de ML
carreras_data = []
for carrera, info in CARRERAS.items():
    # Combinar todas las características en un solo texto
    texto_carrera = " ".join(info["intereses"] + info["aptitudes"] + info["personalidad"])
    carreras_data.append({
        "carrera": carrera,
        "texto": texto_carrera,
        "intereses": info["intereses"],
        "aptitudes": info["aptitudes"],
        "personalidad": info["personalidad"]
    })

df_carreras = pd.DataFrame(carreras_data)

# 4. Modelo de Machine Learning para clasificación
vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(df_carreras["texto"])

# Crear etiquetas para el modelo (usar nombres de carreras)
model = MultinomialNB()
model.fit(X_vec, df_carreras["carrera"])

# 5. Esquemas de entrada y salida
class PerfilUsuario(BaseModel):
    intereses: List[str]
    aptitudes: Optional[List[str]] = []
    personalidad: Optional[List[str]] = []

class CarreraRecomendada(BaseModel):
    carrera: str
    puntuacion: float
    descripcion: str
    duracion: str
    campo_laboral: str
    compatibilidad: str

class RespuestaVocacional(BaseModel):
    mensaje: str
    sugerencias: List[CarreraRecomendada]
    perfil_analizado: dict

class ErrorResponse(BaseModel):
    error: str

# 6. Rutas de la API

@app.get("/")
async def root():
    """Endpoint raíz con información básica"""
    return {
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

@app.get("/carreras")
async def obtener_carreras():
    """Obtiene todas las carreras disponibles en el sistema"""
    carreras_info = []
    for carrera, info in CARRERAS.items():
        carreras_info.append({
            "nombre": carrera,
            "descripcion": info["descripcion"],
            "duracion": info["duracion"],
            "campo_laboral": info["campo_laboral"],
            "intereses": info["intereses"],
            "aptitudes": info["aptitudes"],
            "personalidad": info["personalidad"]
        })
    
    return {
        "total_carreras": len(carreras_info),
        "carreras": carreras_info
    }

@app.post("/recomendar/", response_model=RespuestaVocacional)
async def recomendar_carreras(perfil: PerfilUsuario):
    """
    Analiza el perfil del usuario y recomienda carreras compatibles
    """
    if not perfil.intereses and not perfil.aptitudes and not perfil.personalidad:
        raise HTTPException(
            status_code=400,
            detail="Debe proporcionar al menos intereses, aptitudes o personalidad"
        )
    
    # Convertir a minúsculas para comparación
    intereses = [i.lower() for i in perfil.intereses]
    aptitudes = [a.lower() for a in perfil.aptitudes]
    personalidad = [p.lower() for p in perfil.personalidad]
    
    # Calcular puntuaciones para cada carrera
    puntuaciones = {}
    
    for carrera, caracteristicas in CARRERAS.items():
        puntuacion = 0
        
        # Puntuar intereses (peso 40%)
        matches_intereses = sum(1 for interes in caracteristicas['intereses'] if interes in intereses)
        puntuacion += (matches_intereses / len(caracteristicas['intereses'])) * 40
        
        # Puntuar aptitudes (peso 35%)
        if aptitudes:
            matches_aptitudes = sum(1 for aptitud in caracteristicas['aptitudes'] if aptitud in aptitudes)
            puntuacion += (matches_aptitudes / len(caracteristicas['aptitudes'])) * 35
        
        # Puntuar personalidad (peso 25%)
        if personalidad:
            matches_personalidad = sum(1 for per in caracteristicas['personalidad'] if per in personalidad)
            puntuacion += (matches_personalidad / len(caracteristicas['personalidad'])) * 25
        
        puntuaciones[carrera] = puntuacion
    
    # Ordenar carreras por puntuación
    carreras_ordenadas = sorted(puntuaciones.items(), key=lambda x: x[1], reverse=True)
    
    # Obtener las 3 mejores opciones
    mejores_opciones = []
    for carrera, puntuacion in carreras_ordenadas[:3]:
        if puntuacion > 0:  # Solo incluir carreras con puntuación > 0
            mejores_opciones.append(CarreraRecomendada(
                carrera=carrera,
                puntuacion=round(puntuacion, 1),
                descripcion=CARRERAS[carrera]["descripcion"],
                duracion=CARRERAS[carrera]["duracion"],
                campo_laboral=CARRERAS[carrera]["campo_laboral"],
                compatibilidad=get_compatibilidad_level(puntuacion)
            ))
    
    if not mejores_opciones:
        return RespuestaVocacional(
            mensaje="No se encontraron carreras compatibles con tu perfil. Intenta ser más específico en tus intereses.",
            sugerencias=[],
            perfil_analizado={
                "intereses": intereses,
                "aptitudes": aptitudes,
                "personalidad": personalidad
            }
        )
    
    return RespuestaVocacional(
        mensaje=f"Basado en tu perfil, estas son las carreras que mejor se adaptan a ti:",
        sugerencias=mejores_opciones,
        perfil_analizado={
            "intereses": intereses,
            "aptitudes": aptitudes,
            "personalidad": personalidad
        }
    )

@app.get("/estadisticas")
async def obtener_estadisticas():
    """Obtiene estadísticas del sistema de carreras"""
    total_carreras = len(CARRERAS)
    
    # Contar intereses únicos
    todos_intereses = set()
    for info in CARRERAS.values():
        todos_intereses.update(info["intereses"])
    
    return {
        "total_carreras": total_carreras,
        "intereses_unicos": len(todos_intereses),
        "carreras_disponibles": list(CARRERAS.keys())
    }

@app.get("/carrera/{carrera_id}")
async def obtener_carrera_por_id(carrera_id: int):
    """Obtiene una carrera específica por su ID"""
    carreras_list = list(CARRERAS.keys())
    
    if carrera_id < 0 or carrera_id >= len(carreras_list):
        raise HTTPException(
            status_code=404,
            detail="ID de carrera no válido"
        )
    
    carrera_nombre = carreras_list[carrera_id]
    info = CARRERAS[carrera_nombre]
    
    return {
        "id": carrera_id,
        "carrera": carrera_nombre,
        "descripcion": info["descripcion"],
        "duracion": info["duracion"],
        "campo_laboral": info["campo_laboral"],
        "intereses": info["intereses"],
        "aptitudes": info["aptitudes"],
        "personalidad": info["personalidad"]
    }

def get_compatibilidad_level(puntuacion):
    """Determina el nivel de compatibilidad basado en la puntuación"""
    if puntuacion >= 70:
        return "Muy Alta"
    elif puntuacion >= 50:
        return "Alta"
    elif puntuacion >= 30:
        return "Media"
    else:
        return "Baja"

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
