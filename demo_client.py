"""
Cliente de demostración para el servidor MCP de finanzas
Ejecuta ejemplos predefinidos para mostrar las capacidades del servidor.
"""
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def demo():
    """Ejecuta la demostración del servidor MCP"""
    print("=" * 60)
    print("DEMO MCP - CALCULADORA FINANCIERA")
    print("=" * 60)
    print()
    
    # Configurar conexión al servidor MCP
    server_params = StdioServerParameters(
        command="python",
        args=["server.py"]
    )
    
    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                # Inicializar
                await session.initialize()
                
                print("🔧 Herramientas disponibles:")
                print("-" * 60)
                tools = await session.list_tools()
                for tool in tools.tools:
                    print(f"  • {tool.name}")
                    print(f"    {tool.description}")
                    print()
                
                print("=" * 60)
                print("DEMO 1: Conversión de Moneda")
                print("=" * 60)
                print("Convirtiendo 1,000 USD a MXN con tasa de cambio 20.5")
                print()
                resultado1 = await session.call_tool(
                    "convertir_moneda",
                    {
                        "cantidad": 1000,
                        "moneda_origen": "USD",
                        "moneda_destino": "MXN",
                        "tasa_cambio": 20.5
                    }
                )
                print(resultado1.content[0].text)
                print()
                
                print("=" * 60)
                print("DEMO 2: Interés Simple")
                print("=" * 60)
                print("Calculando interés simple de $10,000 al 5% anual por 2 años")
                print()
                resultado2 = await session.call_tool(
                    "calcular_interes_simple",
                    {
                        "capital": 10000,
                        "tasa": 0.05,
                        "tiempo": 2
                    }
                )
                print(resultado2.content[0].text)
                print()
                
                print("=" * 60)
                print("DEMO 3: Valor Futuro (Interés Compuesto)")
                print("=" * 60)
                print("Calculando valor futuro de $5,000 al 10% anual en 5 años")
                print()
                resultado3 = await session.call_tool(
                    "calcular_valor_futuro",
                    {
                        "capital": 5000,
                        "tasa": 0.10,
                        "tiempo": 5
                    }
                )
                print(resultado3.content[0].text)
                print()
                
                print("=" * 60)
                print("DEMO 4: Conversión de Tasa de Interés")
                print("=" * 60)
                print("Convirtiendo tasa anual del 12% a tasa mensual")
                print()
                resultado4 = await session.call_tool(
                    "convertir_tasa",
                    {
                        "tasa": 0.12,
                        "periodo_origen": "anual",
                        "periodo_destino": "mensual"
                    }
                )
                print(resultado4.content[0].text)
                print()
                
                print("=" * 60)
                print("✅ Demostración completada exitosamente")
                print("=" * 60)
    
    except FileNotFoundError:
        print("❌ Error: No se encontró Python o server.py")
        print("   Asegúrate de tener Python instalado y que server.py esté en el mismo directorio")
    except Exception as e:
        print(f"❌ Error durante la demostración: {str(e)}")
        print("   Verifica que todas las dependencias estén instaladas correctamente")

if __name__ == "__main__":
    asyncio.run(demo())
