# Demo MCP - Calculadora Financiera

Una demostración simple de MCP (Model Context Protocol) con herramientas financieras básicas diseñada para perfiles funcionales de finanzas sin experiencia técnica.

## ¿Qué es esto?

Este proyecto muestra cómo usar MCP para crear herramientas financieras que pueden ser utilizadas por asistentes de IA como Claude. Incluye herramientas básicas y avanzadas:

**Herramientas Básicas:**
- **Conversión de monedas**: Convierte cantidades entre diferentes monedas
- **Interés simple**: Calcula el interés simple sobre un capital
- **Valor futuro**: Calcula el valor futuro con interés compuesto
- **Conversión de tasas**: Convierte tasas de interés entre diferentes periodos

**Herramientas Avanzadas:**
- **Obtención de datos de mercado**: Precios actuales e históricos de acciones y criptomonedas desde Yahoo Finance
- **Análisis de IA**: Análisis de tendencias, indicadores técnicos y recomendaciones
- **Generación de informes**: Informes financieros completos con análisis y gráficos

## Requisitos Previos

- **Python 3.8 o superior**: Si no lo tienes, descárgalo de [python.org](https://www.python.org/downloads/)
  - Durante la instalación, **marca la opción "Add Python to PATH"** (esto es importante)
- **Conexión a internet**: Necesaria para instalar dependencias y obtener datos de mercado
- **OpenAI API Key (Opcional)**: Solo si quieres análisis avanzado de IA. Obtén una en [platform.openai.com](https://platform.openai.com/api-keys)

## Instalación Rápida (Windows)

### Opción 1: Instalación Automática (Recomendada)

1. Haz doble clic en `setup.bat`
2. Espera a que termine la instalación
3. ¡Listo! Ya puedes usar la demo

### Opción 2: Instalación Manual

1. Abre PowerShell o CMD en esta carpeta
2. Ejecuta:
   ```
   pip install -r requirements.txt
   ```

## Uso

### Opción 1: Interfaz Gráfica (Recomendada)

La forma más fácil de usar la calculadora es con la interfaz gráfica:

```
python gui_app.py
```

Esto abrirá una ventana con pestañas para cada herramienta financiera. La interfaz incluye:

- **7 pestañas de herramientas**: 
  - Conversión de moneda, Interés simple, Valor futuro, Conversión de tasa
  - **Datos de Mercado**: Obtén precios actuales e históricos de acciones/criptos
  - **Análisis de IA**: Análisis de tendencias y recomendaciones
  - **Informes**: Genera informes financieros completos
- **Historial de operaciones**: Todas tus operaciones se guardan automáticamente con fecha y hora
- **Gráficos visuales**: Visualización de datos históricos y crecimiento de inversiones
- **Exportar resultados**: Exporta historial a CSV e informes a archivos de texto

#### Características de la Interfaz Gráfica

**Conversión de Moneda:**
- Ingresa la cantidad, monedas de origen y destino, y la tasa de cambio
- El resultado se muestra inmediatamente

**Interés Simple:**
- Ingresa el capital inicial, tasa de interés (en porcentaje), y tiempo en años
- Verás el interés generado y el monto total

**Valor Futuro:**
- Ingresa capital, tasa y tiempo
- Además del resultado, verás un gráfico visual del crecimiento de tu inversión

**Conversión de Tasa:**
- Selecciona la tasa, periodo origen y periodo destino
- Útil para convertir entre tasas anuales, mensuales y diarias

**Datos de Mercado:**
- Ingresa un símbolo (ej: AAPL, TSLA, BTC-USD)
- Obtén precio actual con cambio porcentual
- Visualiza datos históricos con gráficos
- Selecciona diferentes periodos (1 día a 5 años)

**Análisis de IA:**
- Analiza tendencias de precios (alcista/bajista/lateral)
- Calcula indicadores técnicos (RSI, SMA, EMA, volatilidad)
- Recibe recomendaciones basadas en análisis técnico
- Visualiza señales de compra/venta

**Informes:**
- Genera informes financieros completos
- Incluye datos actuales, históricos y análisis
- Exporta informes a archivos de texto
- Ideal para documentar análisis y decisiones

**Historial:**
- Ve todas tus operaciones anteriores
- Limpia el historial cuando quieras
- Exporta a CSV para usar en Excel u otras herramientas

### Opción 2: Demo por Consola

Para ver ejemplos rápidos en la consola:

```
python demo_client.py
```

Esto mostrará ejemplos de todas las herramientas disponibles.

### Usar con Claude Desktop

Si tienes Claude Desktop instalado, puedes configurar este servidor MCP para usarlo directamente:

1. Abre la configuración de Claude Desktop
2. Busca la sección de servidores MCP
3. Agrega este servidor con la configuración:
   ```json
   {
     "mcpServers": {
       "finanzas-demo": {
         "command": "python",
         "args": ["ruta/completa/a/server.py"]
       }
     }
   }
   ```
4. Reinicia Claude Desktop
5. Ahora puedes preguntar a Claude cosas como:
   - "Convierte 500 USD a MXN con tasa 20.5"
   - "Calcula el interés simple de 10000 pesos al 5% anual por 2 años"

## Herramientas Disponibles

### 1. convertir_moneda

Convierte una cantidad de una moneda a otra usando una tasa de cambio.

**Parámetros:**
- `cantidad`: Cantidad a convertir (número)
- `moneda_origen`: Moneda de origen (ej: "USD", "EUR", "MXN")
- `moneda_destino`: Moneda de destino (ej: "USD", "EUR", "MXN")
- `tasa_cambio`: Tasa de cambio (ej: 20.5 significa 1 USD = 20.5 MXN)

**Ejemplo:**
```
Convierte 1000 USD a MXN con tasa 20.5
Resultado: 1,000.00 USD = 20,500.00 MXN
```

### 2. calcular_interes_simple

Calcula el interés simple usando la fórmula: I = P × r × t

**Parámetros:**
- `capital`: Capital inicial (número)
- `tasa`: Tasa de interés anual como decimal (0.05 = 5%)
- `tiempo`: Tiempo en años (número)

**Ejemplo:**
```
Capital: $10,000
Tasa: 5% anual
Tiempo: 2 años
Resultado: Interés = $1,000, Monto total = $11,000
```

### 3. calcular_valor_futuro

Calcula el valor futuro con interés compuesto: VF = P × (1 + r)^t

**Parámetros:**
- `capital`: Capital inicial (número)
- `tasa`: Tasa de interés anual como decimal (0.10 = 10%)
- `tiempo`: Tiempo en años (número)

**Ejemplo:**
```
Capital: $5,000
Tasa: 10% anual
Tiempo: 5 años
Resultado: Valor futuro = $8,052.55
```

### 4. convertir_tasa

Convierte una tasa de interés entre diferentes periodos (anual, mensual, diario).

**Parámetros:**
- `tasa`: Tasa de interés como decimal (0.12 = 12%)
- `periodo_origen`: Periodo de origen ("anual", "mensual", "diario")
- `periodo_destino`: Periodo de destino ("anual", "mensual", "diario")

**Ejemplo:**
```
Tasa anual: 12%
Resultado: Tasa mensual = 1.0000%
```

## Solución de Problemas

### Error: "Python no está instalado"

- Descarga Python de [python.org](https://www.python.org/downloads/)
- Durante la instalación, asegúrate de marcar "Add Python to PATH"
- Reinicia tu terminal después de instalar

### Error: "pip no está disponible"

- Reinstala Python y asegúrate de incluir pip
- O ejecuta: `python -m ensurepip --upgrade`

### Error: "No se pueden instalar las dependencias"

- Verifica tu conexión a internet
- Intenta ejecutar: `pip install --upgrade pip`
- Luego ejecuta: `pip install -r requirements.txt`

### Error: "No se encontró server.py"

- Asegúrate de ejecutar `demo_client.py` desde la misma carpeta donde está `server.py`
- Verifica que ambos archivos estén en el mismo directorio

### Los resultados no se muestran correctamente

- Verifica que estés usando Python 3.8 o superior
- Asegúrate de tener todas las dependencias instaladas: `pip install -r requirements.txt`

### Error al abrir la interfaz gráfica

- Asegúrate de tener tkinter instalado (viene con Python en Windows)
- Si usas Linux, puede que necesites instalar: `sudo apt-get install python3-tk`
- Verifica que matplotlib esté instalado: `pip install matplotlib`

### La interfaz gráfica se congela al calcular

- Esto es normal durante el cálculo, el servidor MCP se está conectando
- Si se congela por más de 10 segundos, cierra y vuelve a abrir la aplicación
- Asegúrate de que `server.py` esté en el mismo directorio que `gui_app.py`

## Exportar Resultados

### Desde la Interfaz Gráfica

1. Ve a la pestaña "Historial"
2. Haz clic en "Exportar a CSV"
3. Elige dónde guardar el archivo
4. El archivo CSV incluirá: fecha/hora, tipo de operación, parámetros y resultados

El archivo CSV puede abrirse en Excel, Google Sheets o cualquier programa de hojas de cálculo.

## Configuración de API Keys (Opcional)

Para usar análisis avanzado de IA con OpenAI:

1. Crea un archivo `.env` en la raíz del proyecto
2. Agrega tu API key:
   ```
   OPENAI_API_KEY=tu_api_key_aqui
   ```
3. La aplicación funcionará con análisis básico si no configuras la key

**Nota**: Sin API key de OpenAI, la aplicación funciona completamente pero con análisis técnico básico (sin resúmenes inteligentes de IA).

## Estructura del Proyecto

```
MCP/
├── server.py              # Servidor MCP con las herramientas financieras
├── demo_client.py          # Cliente de demostración (consola)
├── gui_app.py             # Interfaz gráfica de escritorio
├── mcp_client.py          # Cliente MCP reutilizable
├── data_fetcher.py        # Obtención de datos de Yahoo Finance
├── ai_analyzer.py         # Análisis de IA y recomendaciones
├── report_generator.py    # Generador de informes financieros
├── requirements.txt       # Dependencias del proyecto
├── setup.bat              # Script de instalación automática
├── .env.example           # Ejemplo de variables de entorno
└── README.md              # Este archivo
```

## Modos de Uso

Este proyecto ofrece tres formas de usar las herramientas financieras:

1. **Interfaz Gráfica** (`gui_app.py`): La forma más fácil y visual, ideal para usuarios sin experiencia técnica
2. **Demo por Consola** (`demo_client.py`): Ejemplos rápidos para ver cómo funcionan las herramientas
3. **Integración con Claude Desktop**: Configura el servidor MCP para usar las herramientas directamente desde Claude

## Ejemplos de Uso

### Obtener Precio de una Acción

En la pestaña "Datos de Mercado":
1. Ingresa un símbolo (ej: `AAPL` para Apple, `TSLA` para Tesla)
2. Haz clic en "Obtener Precio Actual"
3. Verás el precio, cambio y porcentaje de cambio

### Analizar Tendencia

En la pestaña "Análisis de IA":
1. Ingresa un símbolo
2. Selecciona un periodo (recomendado: 3 meses)
3. Haz clic en "Analizar"
4. Verás indicadores técnicos, tendencia y recomendaciones

### Generar Informe Completo

En la pestaña "Informes":
1. Ingresa un símbolo
2. Selecciona periodo de análisis
3. Haz clic en "Generar Informe"
4. El informe incluirá: datos actuales, históricos, análisis técnico y recomendaciones
5. Puedes exportarlo con "Exportar a Archivo"

### Símbolos Comunes

- **Acciones**: AAPL (Apple), MSFT (Microsoft), GOOGL (Google), TSLA (Tesla), AMZN (Amazon)
- **Criptomonedas**: BTC-USD (Bitcoin), ETH-USD (Ethereum), ADA-USD (Cardano)
- **Índices**: ^GSPC (S&P 500), ^DJI (Dow Jones), ^IXIC (NASDAQ)

## Próximos Pasos

Una vez que hayas probado esta demo, puedes:

1. **Personalizar las herramientas**: Edita `server.py` para agregar más cálculos financieros
2. **Mejorar análisis**: Agrega más indicadores técnicos en `ai_analyzer.py`
3. **Crear más herramientas**: Agrega cálculos de préstamos, amortizaciones, etc.
4. **Mejorar la interfaz**: Personaliza `gui_app.py` para agregar más gráficos o funcionalidades
5. **Integrar más fuentes**: Conecta a otras APIs financieras además de Yahoo Finance

## Soporte

Si tienes problemas o preguntas:

1. Revisa la sección de "Solución de Problemas" arriba
2. Verifica que Python esté correctamente instalado: `python --version`
3. Verifica que las dependencias estén instaladas: `pip list | findstr mcp`

---

**Nota**: Esta es una demostración educativa. Para uso en producción, considera agregar validaciones adicionales, manejo de errores más robusto, y conexión a fuentes de datos reales.
