"""
Módulo para obtener datos financieros de Yahoo Finance
Usa yfinance para obtener datos de mercado sin necesidad de API keys
"""
import yfinance as yf
import pandas as pd
from typing import Optional, Dict, Any
from datetime import datetime, timedelta
import time


class DataCache:
    """Cache simple en memoria para evitar llamadas repetidas"""
    def __init__(self, ttl_seconds=300):  # 5 minutos por defecto
        self.cache = {}
        self.ttl = ttl_seconds
    
    def get(self, key: str) -> Optional[Any]:
        """Obtiene un valor del cache si no ha expirado"""
        if key in self.cache:
            data, timestamp = self.cache[key]
            if time.time() - timestamp < self.ttl:
                return data
            else:
                del self.cache[key]
        return None
    
    def set(self, key: str, value: Any):
        """Guarda un valor en el cache"""
        self.cache[key] = (value, time.time())
    
    def clear(self):
        """Limpia el cache"""
        self.cache.clear()


# Cache global
_cache = DataCache()


def obtener_precio_actual(symbol: str) -> Dict[str, Any]:
    """
    Obtiene el precio actual de una acción o criptomoneda
    
    Args:
        symbol: Símbolo del ticker (ej: 'AAPL', 'TSLA', 'BTC-USD')
    
    Returns:
        Diccionario con información del precio actual
    """
    try:
        # Normalizar símbolo
        symbol = symbol.upper().strip()
        
        # Verificar cache
        cache_key = f"precio_{symbol}"
        cached = _cache.get(cache_key)
        if cached:
            return cached
        
        ticker = yf.Ticker(symbol)
        info = ticker.info
        
        # Obtener datos de mercado actuales
        data = ticker.history(period="1d", interval="1m")
        
        if data.empty:
            return {
                "error": f"No se encontraron datos para {symbol}",
                "symbol": symbol
            }
        
        precio_actual = data['Close'].iloc[-1]
        precio_anterior = info.get('previousClose', precio_actual)
        cambio = precio_actual - precio_anterior
        cambio_porcentual = (cambio / precio_anterior * 100) if precio_anterior > 0 else 0
        
        resultado = {
            "symbol": symbol,
            "precio_actual": round(precio_actual, 2),
            "precio_anterior": round(precio_anterior, 2),
            "cambio": round(cambio, 2),
            "cambio_porcentual": round(cambio_porcentual, 2),
            "moneda": info.get('currency', 'USD'),
            "nombre": info.get('longName', symbol),
            "timestamp": datetime.now().isoformat(),
            "error": None
        }
        
        # Guardar en cache
        _cache.set(cache_key, resultado)
        return resultado
        
    except Exception as e:
        return {
            "error": f"Error al obtener precio: {str(e)}",
            "symbol": symbol
        }


def obtener_historico(symbol: str, periodo: str = "1mo") -> Dict[str, Any]:
    """
    Obtiene datos históricos de una acción
    
    Args:
        symbol: Símbolo del ticker
        periodo: Periodo de datos ('1d', '5d', '1mo', '3mo', '6mo', '1y', '2y', '5y', '10y', 'ytd', 'max')
    
    Returns:
        Diccionario con datos históricos y estadísticas
    """
    try:
        symbol = symbol.upper().strip()
        
        # Verificar cache
        cache_key = f"historico_{symbol}_{periodo}"
        cached = _cache.get(cache_key)
        if cached:
            return cached
        
        ticker = yf.Ticker(symbol)
        historico = ticker.history(period=periodo)
        
        if historico.empty:
            return {
                "error": f"No se encontraron datos históricos para {symbol}",
                "symbol": symbol,
                "periodo": periodo
            }
        
        # Calcular estadísticas
        precio_cierre = historico['Close']
        precio_apertura = historico['Open']
        volumen = historico['Volume']
        
        resultado = {
            "symbol": symbol,
            "periodo": periodo,
            "fecha_inicio": historico.index[0].strftime("%Y-%m-%d"),
            "fecha_fin": historico.index[-1].strftime("%Y-%m-%d"),
            "precio_minimo": round(precio_cierre.min(), 2),
            "precio_maximo": round(precio_cierre.max(), 2),
            "precio_promedio": round(precio_cierre.mean(), 2),
            "precio_actual": round(precio_cierre.iloc[-1], 2),
            "volumen_promedio": round(volumen.mean(), 0),
            "volumen_total": round(volumen.sum(), 0),
            "dias_datos": len(historico),
            "datos": historico.to_dict('records')[:100],  # Limitar a 100 registros para no sobrecargar
            "error": None
        }
        
        # Guardar en cache
        _cache.set(cache_key, resultado)
        return resultado
        
    except Exception as e:
        return {
            "error": f"Error al obtener histórico: {str(e)}",
            "symbol": symbol,
            "periodo": periodo
        }


def obtener_informacion_empresa(symbol: str) -> Dict[str, Any]:
    """
    Obtiene información fundamental de una empresa
    
    Args:
        symbol: Símbolo del ticker
    
    Returns:
        Diccionario con información de la empresa
    """
    try:
        symbol = symbol.upper().strip()
        
        # Verificar cache
        cache_key = f"info_{symbol}"
        cached = _cache.get(cache_key)
        if cached:
            return cached
        
        ticker = yf.Ticker(symbol)
        info = ticker.info
        
        if not info or 'symbol' not in info:
            return {
                "error": f"No se encontró información para {symbol}",
                "symbol": symbol
            }
        
        resultado = {
            "symbol": symbol,
            "nombre": info.get('longName', info.get('shortName', symbol)),
            "sector": info.get('sector', 'N/A'),
            "industria": info.get('industry', 'N/A'),
            "descripcion": info.get('longBusinessSummary', 'N/A')[:500],  # Limitar longitud
            "capitalizacion": info.get('marketCap', 0),
            "precio_actual": info.get('currentPrice', info.get('regularMarketPrice', 0)),
            "precio_objetivo": info.get('targetMeanPrice', 0),
            "dividend_yield": info.get('dividendYield', 0),
            "pe_ratio": info.get('trailingPE', 0),
            "pb_ratio": info.get('priceToBook', 0),
            "roe": info.get('returnOnEquity', 0),
            "deuda_total": info.get('totalDebt', 0),
            "efectivo": info.get('totalCash', 0),
            "ingresos": info.get('totalRevenue', 0),
            "ganancias": info.get('netIncomeToCommon', 0),
            "empleados": info.get('fullTimeEmployees', 0),
            "sitio_web": info.get('website', 'N/A'),
            "error": None
        }
        
        # Guardar en cache
        _cache.set(cache_key, resultado)
        return resultado
        
    except Exception as e:
        return {
            "error": f"Error al obtener información: {str(e)}",
            "symbol": symbol
        }


def obtener_noticias(symbol: str, limite: int = 5) -> Dict[str, Any]:
    """
    Obtiene noticias recientes relacionadas con un símbolo
    
    Args:
        symbol: Símbolo del ticker
        limite: Número máximo de noticias a retornar
    
    Returns:
        Diccionario con lista de noticias
    """
    try:
        symbol = symbol.upper().strip()
        
        # Verificar cache
        cache_key = f"noticias_{symbol}_{limite}"
        cached = _cache.get(cache_key)
        if cached:
            return cached
        
        ticker = yf.Ticker(symbol)
        noticias = ticker.news
        
        if not noticias:
            return {
                "symbol": symbol,
                "noticias": [],
                "total": 0,
                "error": None
            }
        
        noticias_formateadas = []
        for noticia in noticias[:limite]:
            noticias_formateadas.append({
                "titulo": noticia.get('title', 'Sin título'),
                "publicador": noticia.get('publisher', 'Desconocido'),
                "fecha": datetime.fromtimestamp(noticia.get('providerPublishTime', 0)).strftime("%Y-%m-%d %H:%M:%S") if noticia.get('providerPublishTime') else 'N/A',
                "enlace": noticia.get('link', ''),
                "resumen": noticia.get('summary', '')[:200]  # Limitar longitud
            })
        
        resultado = {
            "symbol": symbol,
            "noticias": noticias_formateadas,
            "total": len(noticias_formateadas),
            "error": None
        }
        
        # Guardar en cache (TTL más corto para noticias)
        _cache.set(cache_key, resultado)
        return resultado
        
    except Exception as e:
        return {
            "error": f"Error al obtener noticias: {str(e)}",
            "symbol": symbol
        }


def limpiar_cache():
    """Limpia el cache de datos"""
    _cache.clear()
