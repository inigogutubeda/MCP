"""
Módulo para análisis de IA de datos financieros
Incluye análisis básico con pandas e integración opcional con OpenAI
"""
import pandas as pd
import numpy as np
from typing import Dict, Any, Optional
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Intentar importar OpenAI (opcional)
try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
    client = OpenAI(api_key=os.getenv('OPENAI_API_KEY')) if os.getenv('OPENAI_API_KEY') else None
except ImportError:
    OPENAI_AVAILABLE = False
    client = None


def calcular_indicadores_tecnicos(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Calcula indicadores técnicos básicos
    
    Args:
        df: DataFrame con datos históricos (debe tener columnas: Close, Volume)
    
    Returns:
        Diccionario con indicadores calculados
    """
    try:
        if df.empty or 'Close' not in df.columns:
            return {"error": "DataFrame inválido o sin datos"}
        
        close = df['Close']
        volumen = df['Volume'] if 'Volume' in df.columns else pd.Series([0] * len(df))
        
        # Media Móvil Simple (SMA) - 20 y 50 días
        sma_20 = close.rolling(window=min(20, len(close))).mean().iloc[-1] if len(close) >= 20 else close.mean()
        sma_50 = close.rolling(window=min(50, len(close))).mean().iloc[-1] if len(close) >= 50 else close.mean()
        
        # Media Móvil Exponencial (EMA) - 12 y 26 días
        ema_12 = close.ewm(span=min(12, len(close)), adjust=False).mean().iloc[-1]
        ema_26 = close.ewm(span=min(26, len(close)), adjust=False).mean().iloc[-1]
        
        # RSI (Relative Strength Index) - 14 días
        delta = close.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=min(14, len(close))).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=min(14, len(close))).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        rsi_actual = rsi.iloc[-1] if not rsi.empty else 50
        
        # Volatilidad (desviación estándar de retornos)
        retornos = close.pct_change().dropna()
        volatilidad = retornos.std() * np.sqrt(252) * 100  # Anualizada en porcentaje
        
        # Tendencia
        precio_actual = close.iloc[-1]
        precio_inicial = close.iloc[0]
        cambio_total = ((precio_actual - precio_inicial) / precio_inicial) * 100
        
        # Determinar tendencia
        if cambio_total > 5:
            tendencia = "Alcista"
        elif cambio_total < -5:
            tendencia = "Bajista"
        else:
            tendencia = "Lateral"
        
        return {
            "sma_20": round(sma_20, 2),
            "sma_50": round(sma_50, 2),
            "ema_12": round(ema_12, 2),
            "ema_26": round(ema_26, 2),
            "rsi": round(rsi_actual, 2),
            "volatilidad_anual": round(volatilidad, 2),
            "cambio_periodo": round(cambio_total, 2),
            "tendencia": tendencia,
            "precio_actual": round(precio_actual, 2),
            "precio_inicial": round(precio_inicial, 2),
            "error": None
        }
    except Exception as e:
        return {"error": f"Error al calcular indicadores: {str(e)}"}


def analizar_tendencia(datos_historicos: pd.DataFrame) -> Dict[str, Any]:
    """
    Analiza la tendencia de precios
    
    Args:
        datos_historicos: DataFrame con datos históricos
    
    Returns:
        Análisis de tendencia con recomendaciones básicas
    """
    try:
        if datos_historicos.empty:
            return {"error": "No hay datos para analizar"}
        
        indicadores = calcular_indicadores_tecnicos(datos_historicos)
        
        if indicadores.get("error"):
            return indicadores
        
        # Análisis de señales
        precio_actual = indicadores["precio_actual"]
        sma_20 = indicadores["sma_20"]
        sma_50 = indicadores["sma_50"]
        rsi = indicadores["rsi"]
        
        señales = []
        recomendacion = "Neutral"
        
        # Señal de cruce de medias
        if precio_actual > sma_20 > sma_50:
            señales.append("Precio por encima de medias móviles (señal alcista)")
        elif precio_actual < sma_20 < sma_50:
            señales.append("Precio por debajo de medias móviles (señal bajista)")
        
        # Señal RSI
        if rsi > 70:
            señales.append("RSI sobrecomprado (>70) - posible corrección")
            recomendacion = "Considerar tomar ganancias"
        elif rsi < 30:
            señales.append("RSI sobrevendido (<30) - posible rebote")
            recomendacion = "Posible oportunidad de compra"
        
        # Análisis de volatilidad
        if indicadores["volatilidad_anual"] > 30:
            señales.append("Alta volatilidad detectada - mayor riesgo")
        elif indicadores["volatilidad_anual"] < 15:
            señales.append("Baja volatilidad - movimiento estable")
        
        return {
            "tendencia": indicadores["tendencia"],
            "cambio_periodo": indicadores["cambio_periodo"],
            "señales": señales,
            "recomendacion": recomendacion,
            "indicadores": indicadores,
            "error": None
        }
        
    except Exception as e:
        return {"error": f"Error en análisis de tendencia: {str(e)}"}


def resumir_datos_financieros_ia(symbol: str, datos: Dict[str, Any], noticias: Optional[Dict[str, Any]] = None) -> str:
    """
    Genera un resumen inteligente usando OpenAI (si está disponible)
    
    Args:
        symbol: Símbolo del ticker
        datos: Diccionario con datos financieros
        noticias: Diccionario con noticias (opcional)
    
    Returns:
        Resumen en texto
    """
    if not OPENAI_AVAILABLE or not client:
        # Resumen básico sin IA
        return generar_resumen_basico(symbol, datos, noticias)
    
    try:
        # Preparar contexto
        contexto = f"Símbolo: {symbol}\n"
        contexto += f"Precio actual: ${datos.get('precio_actual', 'N/A')}\n"
        contexto += f"Cambio: {datos.get('cambio_porcentual', 0)}%\n"
        
        if 'precio_minimo' in datos:
            contexto += f"Rango 52 semanas: ${datos.get('precio_minimo', 'N/A')} - ${datos.get('precio_maximo', 'N/A')}\n"
        
        if noticias and noticias.get('noticias'):
            contexto += f"\nNoticias recientes: {len(noticias.get('noticias', []))} artículos\n"
        
        prompt = f"""Analiza los siguientes datos financieros y genera un resumen ejecutivo breve (2-3 párrafos) 
        en español que incluya:
        1. Situación actual del activo
        2. Puntos clave a considerar
        3. Contexto del mercado
        
        Datos:
        {contexto}
        
        Resumen:"""
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Eres un analista financiero experto. Genera resúmenes claros y profesionales."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
            temperature=0.7
        )
        
        return response.choices[0].message.content.strip()
        
    except Exception as e:
        # Fallback a resumen básico
        return generar_resumen_basico(symbol, datos, noticias)


def generar_resumen_basico(symbol: str, datos: Dict[str, Any], noticias: Optional[Dict[str, Any]] = None) -> str:
    """Genera un resumen básico sin IA"""
    resumen = f"Resumen de {symbol}\n"
    resumen += "=" * 50 + "\n\n"
    
    resumen += f"Precio actual: ${datos.get('precio_actual', 'N/A')}\n"
    
    cambio = datos.get('cambio_porcentual', 0)
    if cambio > 0:
        resumen += f"Cambio: +{cambio}% (Alcista)\n"
    elif cambio < 0:
        resumen += f"Cambio: {cambio}% (Bajista)\n"
    else:
        resumen += f"Cambio: {cambio}% (Sin cambios)\n"
    
    if 'precio_minimo' in datos:
        resumen += f"Rango: ${datos.get('precio_minimo', 'N/A')} - ${datos.get('precio_maximo', 'N/A')}\n"
    
    if noticias and noticias.get('noticias'):
        resumen += f"\nNoticias recientes: {len(noticias.get('noticias', []))} artículos disponibles\n"
    
    return resumen


def generar_recomendacion(symbol: str, analisis_tendencia: Dict[str, Any], 
                         datos_precio: Dict[str, Any]) -> Dict[str, Any]:
    """
    Genera una recomendación basada en análisis
    
    Args:
        symbol: Símbolo del ticker
        analisis_tendencia: Resultado de analizar_tendencia
        datos_precio: Datos de precio actual
    
    Returns:
        Recomendación con justificación
    """
    try:
        if analisis_tendencia.get("error"):
            return {
                "recomendacion": "No disponible",
                "justificacion": "No se pudo analizar los datos",
                "error": analisis_tendencia.get("error")
            }
        
        tendencia = analisis_tendencia.get("tendencia", "Neutral")
        recomendacion_tecnica = analisis_tendencia.get("recomendacion", "Neutral")
        rsi = analisis_tendencia.get("indicadores", {}).get("rsi", 50)
        cambio = analisis_tendencia.get("cambio_periodo", 0)
        
        # Lógica de recomendación
        recomendacion_final = "Mantener"
        justificacion = []
        
        if tendencia == "Alcista" and rsi < 70:
            recomendacion_final = "Considerar compra"
            justificacion.append(f"Tendencia alcista con {cambio:.2f}% de ganancia")
            justificacion.append(f"RSI en {rsi:.2f} (no sobrecomprado)")
        elif tendencia == "Bajista" and rsi > 30:
            recomendacion_final = "Considerar venta o esperar"
            justificacion.append(f"Tendencia bajista con {cambio:.2f}% de pérdida")
            justificacion.append(f"RSI en {rsi:.2f} (no sobrevendido aún)")
        elif rsi > 70:
            recomendacion_final = "Tomar ganancias"
            justificacion.append("RSI sobrecomprado - posible corrección")
        elif rsi < 30:
            recomendacion_final = "Posible oportunidad"
            justificacion.append("RSI sobrevendido - posible rebote")
        else:
            justificacion.append("Señales mixtas - mantener posición actual")
        
        return {
            "recomendacion": recomendacion_final,
            "justificacion": " | ".join(justificacion),
            "tendencia": tendencia,
            "rsi": rsi,
            "cambio_periodo": cambio,
            "error": None
        }
        
    except Exception as e:
        return {
            "recomendacion": "Error",
            "justificacion": f"Error al generar recomendación: {str(e)}",
            "error": str(e)
        }
