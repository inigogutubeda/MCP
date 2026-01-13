"""
Cliente MCP reutilizable para la interfaz gráfica
Proporciona funciones síncronas simples para interactuar con el servidor MCP
"""
import asyncio
from typing import Optional
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


class MCPClient:
    """Cliente MCP que maneja la conexión y proporciona métodos síncronos"""
    
    def __init__(self):
        self._connected = False
    
    def _run_async(self, coro):
        """Ejecuta una corrutina en un nuevo event loop"""
        try:
            return asyncio.run(coro)
        except Exception as e:
            return f"Error: {str(e)}"
    
    async def _call_tool_async(self, tool_name: str, arguments: dict) -> str:
        """Llama a una herramienta del servidor MCP"""
        try:
            server_params = StdioServerParameters(
                command="python",
                args=["server.py"]
            )
            
            async with stdio_client(server_params) as (read, write):
                async with ClientSession(read, write) as session:
                    await session.initialize()
                    result = await session.call_tool(tool_name, arguments)
                    if result.content:
                        return result.content[0].text
                    return "Error: Sin resultado"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def convertir_moneda(self, cantidad: float, moneda_origen: str, 
                        moneda_destino: str, tasa_cambio: float) -> str:
        """Convierte una cantidad de una moneda a otra"""
        return self._run_async(self._call_tool_async(
            "convertir_moneda",
            {
                "cantidad": cantidad,
                "moneda_origen": moneda_origen,
                "moneda_destino": moneda_destino,
                "tasa_cambio": tasa_cambio
            }
        ))
    
    def calcular_interes_simple(self, capital: float, tasa: float, tiempo: float) -> str:
        """Calcula el interés simple"""
        return self._run_async(self._call_tool_async(
            "calcular_interes_simple",
            {
                "capital": capital,
                "tasa": tasa,
                "tiempo": tiempo
            }
        ))
    
    def calcular_valor_futuro(self, capital: float, tasa: float, tiempo: float) -> str:
        """Calcula el valor futuro con interés compuesto"""
        return self._run_async(self._call_tool_async(
            "calcular_valor_futuro",
            {
                "capital": capital,
                "tasa": tasa,
                "tiempo": tiempo
            }
        ))
    
    def convertir_tasa(self, tasa: float, periodo_origen: str, periodo_destino: str) -> str:
        """Convierte una tasa de interés entre periodos"""
        return self._run_async(self._call_tool_async(
            "convertir_tasa",
            {
                "tasa": tasa,
                "periodo_origen": periodo_origen,
                "periodo_destino": periodo_destino
            }
        ))
    
    def obtener_precio_accion(self, symbol: str) -> str:
        """Obtiene el precio actual de una acción"""
        return self._run_async(self._call_tool_async(
            "obtener_precio_accion",
            {"symbol": symbol}
        ))
    
    def obtener_historico_accion(self, symbol: str, periodo: str = "1mo") -> str:
        """Obtiene datos históricos de una acción"""
        return self._run_async(self._call_tool_async(
            "obtener_historico_accion",
            {"symbol": symbol, "periodo": periodo}
        ))
    
    def analizar_tendencia(self, symbol: str, periodo: str = "3mo") -> str:
        """Analiza la tendencia de una acción"""
        return self._run_async(self._call_tool_async(
            "analizar_tendencia",
            {"symbol": symbol, "periodo": periodo}
        ))
    
    def generar_informe_accion(self, symbol: str, periodo: str = "3mo") -> str:
        """Genera un informe completo de una acción"""
        return self._run_async(self._call_tool_async(
            "generar_informe_accion",
            {"symbol": symbol, "periodo": periodo}
        ))
    
    def disconnect(self):
        """Desconecta del servidor MCP (no-op en este diseño)"""
        pass


# Instancia global del cliente
_client_instance: Optional[MCPClient] = None

def get_client() -> MCPClient:
    """Obtiene o crea la instancia global del cliente MCP"""
    global _client_instance
    if _client_instance is None:
        _client_instance = MCPClient()
    return _client_instance
