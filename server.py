"""
Servidor MCP - Calculadora Financiera
Proporciona herramientas financieras básicas para perfiles funcionales.
"""
import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent
import json
import pandas as pd
from data_fetcher import obtener_precio_actual, obtener_historico, obtener_informacion_empresa, obtener_noticias
from ai_analyzer import analizar_tendencia, generar_recomendacion, resumir_datos_financieros_ia, calcular_indicadores_tecnicos
from report_generator import generar_informe_texto

# Crear servidor MCP
app = Server("finanzas-demo")

@app.list_tools()
async def list_tools() -> list[Tool]:
    """Lista las herramientas financieras disponibles"""
    return [
        Tool(
            name="convertir_moneda",
            description="Convierte una cantidad de una moneda a otra usando una tasa de cambio",
            inputSchema={
                "type": "object",
                "properties": {
                    "cantidad": {"type": "number", "description": "Cantidad a convertir"},
                    "moneda_origen": {"type": "string", "description": "Moneda origen (ej: USD, EUR, MXN)"},
                    "moneda_destino": {"type": "string", "description": "Moneda destino (ej: USD, EUR, MXN)"},
                    "tasa_cambio": {"type": "number", "description": "Tasa de cambio (ej: 1 USD = 20 MXN)"}
                },
                "required": ["cantidad", "moneda_origen", "moneda_destino", "tasa_cambio"]
            }
        ),
        Tool(
            name="calcular_interes_simple",
            description="Calcula el interés simple: I = P * r * t",
            inputSchema={
                "type": "object",
                "properties": {
                    "capital": {"type": "number", "description": "Capital inicial (P)"},
                    "tasa": {"type": "number", "description": "Tasa de interés anual (ej: 0.05 para 5%)"},
                    "tiempo": {"type": "number", "description": "Tiempo en años (t)"}
                },
                "required": ["capital", "tasa", "tiempo"]
            }
        ),
        Tool(
            name="calcular_valor_futuro",
            description="Calcula el valor futuro con interés compuesto: VF = P * (1 + r)^t",
            inputSchema={
                "type": "object",
                "properties": {
                    "capital": {"type": "number", "description": "Capital inicial (P)"},
                    "tasa": {"type": "number", "description": "Tasa de interés anual (ej: 0.10 para 10%)"},
                    "tiempo": {"type": "number", "description": "Tiempo en años (t)"}
                },
                "required": ["capital", "tasa", "tiempo"]
            }
        ),
        Tool(
            name="convertir_tasa",
            description="Convierte una tasa de interés entre diferentes periodos",
            inputSchema={
                "type": "object",
                "properties": {
                    "tasa": {"type": "number", "description": "Tasa de interés"},
                    "periodo_origen": {"type": "string", "description": "Periodo origen (anual, mensual, diario)"},
                    "periodo_destino": {"type": "string", "description": "Periodo destino (anual, mensual, diario)"}
                },
                "required": ["tasa", "periodo_origen", "periodo_destino"]
            }
        ),
        Tool(
            name="obtener_precio_accion",
            description="Obtiene el precio actual de una acción o criptomoneda desde Yahoo Finance",
            inputSchema={
                "type": "object",
                "properties": {
                    "symbol": {"type": "string", "description": "Símbolo del ticker (ej: AAPL, TSLA, BTC-USD)"}
                },
                "required": ["symbol"]
            }
        ),
        Tool(
            name="obtener_historico_accion",
            description="Obtiene datos históricos de una acción con opciones de periodo",
            inputSchema={
                "type": "object",
                "properties": {
                    "symbol": {"type": "string", "description": "Símbolo del ticker"},
                    "periodo": {"type": "string", "description": "Periodo: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max", "default": "1mo"}
                },
                "required": ["symbol"]
            }
        ),
        Tool(
            name="analizar_tendencia",
            description="Analiza la tendencia de precios de una acción usando indicadores técnicos",
            inputSchema={
                "type": "object",
                "properties": {
                    "symbol": {"type": "string", "description": "Símbolo del ticker"},
                    "periodo": {"type": "string", "description": "Periodo para análisis histórico", "default": "3mo"}
                },
                "required": ["symbol"]
            }
        ),
        Tool(
            name="comparar_acciones",
            description="Compara múltiples acciones mostrando precios y cambios",
            inputSchema={
                "type": "object",
                "properties": {
                    "symbols": {"type": "array", "items": {"type": "string"}, "description": "Lista de símbolos a comparar (ej: [\"AAPL\", \"MSFT\", \"GOOGL\"])"}
                },
                "required": ["symbols"]
            }
        ),
        Tool(
            name="generar_informe_accion",
            description="Genera un informe completo de una acción incluyendo datos, análisis y recomendaciones",
            inputSchema={
                "type": "object",
                "properties": {
                    "symbol": {"type": "string", "description": "Símbolo del ticker"},
                    "periodo": {"type": "string", "description": "Periodo para análisis", "default": "3mo"}
                },
                "required": ["symbol"]
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """Ejecuta las herramientas financieras"""
    
    try:
        if name == "convertir_moneda":
            cantidad = arguments.get("cantidad")
            tasa = arguments.get("tasa_cambio")
            moneda_origen = arguments.get("moneda_origen", "")
            moneda_destino = arguments.get("moneda_destino", "")
            
            if cantidad is None or tasa is None:
                return [TextContent(
                    type="text",
                    text="Error: Faltan parámetros requeridos (cantidad, tasa_cambio)"
                )]
            
            resultado = cantidad * tasa
            return [TextContent(
                type="text",
                text=f"💰 Conversión de Moneda\n\n{cantidad:,.2f} {moneda_origen} = {resultado:,.2f} {moneda_destino}\nTasa de cambio: {tasa}"
            )]
        
        elif name == "calcular_interes_simple":
            capital = arguments.get("capital")
            tasa = arguments.get("tasa")
            tiempo = arguments.get("tiempo")
            
            if capital is None or tasa is None or tiempo is None:
                return [TextContent(
                    type="text",
                    text="Error: Faltan parámetros requeridos (capital, tasa, tiempo)"
                )]
            
            interes = capital * tasa * tiempo
            monto_total = capital + interes
            return [TextContent(
                type="text",
                text=f"📊 Interés Simple\n\nCapital inicial: ${capital:,.2f}\nTasa de interés: {tasa*100:.2f}% anual\nTiempo: {tiempo} años\n\nInterés generado: ${interes:,.2f}\nMonto total: ${monto_total:,.2f}"
            )]
        
        elif name == "calcular_valor_futuro":
            capital = arguments.get("capital")
            tasa = arguments.get("tasa")
            tiempo = arguments.get("tiempo")
            
            if capital is None or tasa is None or tiempo is None:
                return [TextContent(
                    type="text",
                    text="Error: Faltan parámetros requeridos (capital, tasa, tiempo)"
                )]
            
            valor_futuro = capital * ((1 + tasa) ** tiempo)
            ganancia = valor_futuro - capital
            return [TextContent(
                type="text",
                text=f"📈 Valor Futuro (Interés Compuesto)\n\nCapital inicial: ${capital:,.2f}\nTasa de interés: {tasa*100:.2f}% anual\nTiempo: {tiempo} años\n\nValor futuro: ${valor_futuro:,.2f}\nGanancia total: ${ganancia:,.2f}"
            )]
        
        elif name == "convertir_tasa":
            tasa = arguments.get("tasa")
            origen = arguments.get("periodo_origen", "").lower()
            destino = arguments.get("periodo_destino", "").lower()
            
            if tasa is None:
                return [TextContent(
                    type="text",
                    text="Error: Falta el parámetro requerido (tasa)"
                )]
            
            # Convertir a anual primero
            if origen == "mensual":
                tasa_anual = tasa * 12
            elif origen == "diario":
                tasa_anual = tasa * 365
            elif origen == "anual":
                tasa_anual = tasa
            else:
                return [TextContent(
                    type="text",
                    text=f"Error: Periodo origen '{origen}' no válido. Use: anual, mensual, o diario"
                )]
            
            # Convertir a destino
            if destino == "mensual":
                tasa_convertida = tasa_anual / 12
            elif destino == "diario":
                tasa_convertida = tasa_anual / 365
            elif destino == "anual":
                tasa_convertida = tasa_anual
            else:
                return [TextContent(
                    type="text",
                    text=f"Error: Periodo destino '{destino}' no válido. Use: anual, mensual, o diario"
                )]
            
            return [TextContent(
                type="text",
                text=f"🔄 Conversión de Tasa de Interés\n\nTasa {origen}: {tasa*100:.4f}%\nTasa {destino}: {tasa_convertida*100:.4f}%"
            )]
        
        elif name == "obtener_precio_accion":
            symbol = arguments.get("symbol", "").strip().upper()
            if not symbol:
                return [TextContent(type="text", text="Error: Símbolo requerido")]
            
            datos = obtener_precio_actual(symbol)
            if datos.get("error"):
                return [TextContent(type="text", text=f"❌ Error: {datos['error']}")]
            
            resultado = f"📈 Precio de {datos['nombre']} ({datos['symbol']})\n\n"
            resultado += f"Precio Actual: ${datos['precio_actual']:,.2f} {datos['moneda']}\n"
            resultado += f"Precio Anterior: ${datos['precio_anterior']:,.2f} {datos['moneda']}\n"
            signo = "+" if datos['cambio'] >= 0 else ""
            resultado += f"Cambio: {signo}${datos['cambio']:,.2f} ({signo}{datos['cambio_porcentual']:.2f}%)\n"
            resultado += f"Última actualización: {datos['timestamp']}"
            
            return [TextContent(type="text", text=resultado)]
        
        elif name == "obtener_historico_accion":
            symbol = arguments.get("symbol", "").strip().upper()
            periodo = arguments.get("periodo", "1mo")
            if not symbol:
                return [TextContent(type="text", text="Error: Símbolo requerido")]
            
            datos = obtener_historico(symbol, periodo)
            if datos.get("error"):
                return [TextContent(type="text", text=f"❌ Error: {datos['error']}")]
            
            resultado = f"📊 Datos Históricos - {symbol}\n\n"
            resultado += f"Periodo: {datos['fecha_inicio']} a {datos['fecha_fin']}\n"
            resultado += f"Días de datos: {datos['dias_datos']}\n\n"
            resultado += f"Precio Mínimo: ${datos['precio_minimo']:,.2f}\n"
            resultado += f"Precio Máximo: ${datos['precio_maximo']:,.2f}\n"
            resultado += f"Precio Promedio: ${datos['precio_promedio']:,.2f}\n"
            resultado += f"Precio Actual: ${datos['precio_actual']:,.2f}\n\n"
            resultado += f"Volumen Promedio: {datos['volumen_promedio']:,.0f}\n"
            resultado += f"Volumen Total: {datos['volumen_total']:,.0f}"
            
            return [TextContent(type="text", text=resultado)]
        
        elif name == "analizar_tendencia":
            symbol = arguments.get("symbol", "").strip().upper()
            periodo = arguments.get("periodo", "3mo")
            if not symbol:
                return [TextContent(type="text", text="Error: Símbolo requerido")]
            
            # Obtener datos históricos
            datos_hist = obtener_historico(symbol, periodo)
            if datos_hist.get("error"):
                return [TextContent(type="text", text=f"❌ Error: {datos_hist['error']}")]
            
            # Convertir a DataFrame para análisis
            import yfinance as yf
            ticker = yf.Ticker(symbol)
            df = ticker.history(period=periodo)
            
            if df.empty:
                return [TextContent(type="text", text=f"❌ Error: No se pudieron obtener datos para {symbol}")]
            
            # Analizar tendencia
            analisis = analizar_tendencia(df)
            if analisis.get("error"):
                return [TextContent(type="text", text=f"❌ Error: {analisis['error']}")]
            
            resultado = f"🔍 Análisis de Tendencia - {symbol}\n\n"
            resultado += f"Tendencia: {analisis['tendencia']}\n"
            resultado += f"Cambio en el periodo: {analisis['cambio_periodo']:+.2f}%\n\n"
            
            indicadores = analisis.get('indicadores', {})
            if indicadores:
                resultado += "Indicadores Técnicos:\n"
                resultado += f"  RSI: {indicadores.get('rsi', 'N/A')}\n"
                resultado += f"  Volatilidad Anual: {indicadores.get('volatilidad_anual', 'N/A')}%\n"
                resultado += f"  SMA 20: ${indicadores.get('sma_20', 'N/A')}\n"
                resultado += f"  SMA 50: ${indicadores.get('sma_50', 'N/A')}\n\n"
            
            if analisis.get('señales'):
                resultado += "Señales Detectadas:\n"
                for señal in analisis['señales']:
                    resultado += f"  • {señal}\n"
                resultado += "\n"
            
            resultado += f"Recomendación: {analisis.get('recomendacion', 'Neutral')}"
            
            return [TextContent(type="text", text=resultado)]
        
        elif name == "comparar_acciones":
            symbols = arguments.get("symbols", [])
            if not symbols or not isinstance(symbols, list):
                return [TextContent(type="text", text="Error: Lista de símbolos requerida")]
            
            resultado = "📊 Comparación de Acciones\n\n"
            resultados = []
            
            for symbol in symbols[:5]:  # Limitar a 5 para no sobrecargar
                symbol = symbol.strip().upper()
                datos = obtener_precio_actual(symbol)
                if not datos.get("error"):
                    resultados.append(datos)
            
            if not resultados:
                return [TextContent(type="text", text="❌ Error: No se pudieron obtener datos de ninguna acción")]
            
            # Formatear tabla
            resultado += f"{'Símbolo':<10} {'Precio':<15} {'Cambio %':<12} {'Nombre':<30}\n"
            resultado += "-" * 70 + "\n"
            
            for datos in resultados:
                cambio = datos.get('cambio_porcentual', 0)
                signo = "+" if cambio >= 0 else ""
                resultado += f"{datos['symbol']:<10} ${datos['precio_actual']:<14.2f} {signo}{cambio:<11.2f}% {datos['nombre'][:29]:<30}\n"
            
            return [TextContent(type="text", text=resultado)]
        
        elif name == "generar_informe_accion":
            symbol = arguments.get("symbol", "").strip().upper()
            periodo = arguments.get("periodo", "3mo")
            if not symbol:
                return [TextContent(type="text", text="Error: Símbolo requerido")]
            
            # Obtener todos los datos necesarios
            datos_precio = obtener_precio_actual(symbol)
            datos_historico = obtener_historico(symbol, periodo)
            datos_empresa = obtener_informacion_empresa(symbol)
            noticias = obtener_noticias(symbol, limite=3)
            
            # Obtener DataFrame para análisis
            import yfinance as yf
            ticker = yf.Ticker(symbol)
            df = ticker.history(period=periodo)
            
            analisis = None
            recomendacion = None
            resumen_ia = None
            
            if not df.empty:
                analisis = analizar_tendencia(df)
                if not analisis.get("error"):
                    recomendacion = generar_recomendacion(symbol, analisis, datos_precio)
                    resumen_ia = resumir_datos_financieros_ia(symbol, datos_precio, noticias)
            
            # Generar informe
            informe = generar_informe_texto(
                symbol, datos_precio, datos_historico, datos_empresa,
                analisis, recomendacion, resumen_ia
            )
            
            return [TextContent(type="text", text=informe)]
        
        else:
            return [TextContent(
                type="text",
                text=f"Error: Herramienta '{name}' no encontrada"
            )]
    
    except Exception as e:
        return [TextContent(
            type="text",
            text=f"Error al ejecutar la herramienta: {str(e)}"
        )]

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())
