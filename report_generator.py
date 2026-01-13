"""
Generador de informes financieros
Crea informes en texto y PDF con análisis y datos financieros
"""
from datetime import datetime
from typing import Dict, Any, Optional
import os


def formatear_datos_para_informe(datos: Dict[str, Any]) -> str:
    """
    Formatea datos financieros para incluir en informe
    
    Args:
        datos: Diccionario con datos financieros
    
    Returns:
        Texto formateado
    """
    texto = ""
    
    if 'precio_actual' in datos:
        texto += f"Precio Actual: ${datos['precio_actual']:,.2f}\n"
    
    if 'cambio' in datos and 'cambio_porcentual' in datos:
        cambio = datos['cambio']
        cambio_pct = datos['cambio_porcentual']
        signo = "+" if cambio >= 0 else ""
        texto += f"Cambio: {signo}${cambio:,.2f} ({signo}{cambio_pct:.2f}%)\n"
    
    if 'precio_minimo' in datos and 'precio_maximo' in datos:
        texto += f"Rango: ${datos['precio_minimo']:,.2f} - ${datos['precio_maximo']:,.2f}\n"
    
    if 'volumen_promedio' in datos:
        texto += f"Volumen Promedio: {datos['volumen_promedio']:,.0f}\n"
    
    return texto


def generar_informe_texto(symbol: str, datos_precio: Dict[str, Any],
                          datos_historico: Optional[Dict[str, Any]] = None,
                          datos_empresa: Optional[Dict[str, Any]] = None,
                          analisis: Optional[Dict[str, Any]] = None,
                          recomendacion: Optional[Dict[str, Any]] = None,
                          resumen_ia: Optional[str] = None) -> str:
    """
    Genera un informe financiero en formato texto
    
    Args:
        symbol: Símbolo del ticker
        datos_precio: Datos de precio actual
        datos_historico: Datos históricos (opcional)
        datos_empresa: Información de la empresa (opcional)
        analisis: Análisis técnico (opcional)
        recomendacion: Recomendación (opcional)
        resumen_ia: Resumen generado por IA (opcional)
    
    Returns:
        Informe completo en texto
    """
    informe = []
    
    # Encabezado
    informe.append("=" * 70)
    informe.append(f"INFORME FINANCIERO - {symbol.upper()}")
    informe.append("=" * 70)
    informe.append(f"Fecha de generación: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    informe.append("")
    
    # Resumen Ejecutivo
    informe.append("RESUMEN EJECUTIVO")
    informe.append("-" * 70)
    if resumen_ia:
        informe.append(resumen_ia)
    else:
        informe.append(f"Análisis financiero de {symbol.upper()}")
        if datos_precio and not datos_precio.get('error'):
            informe.append(f"Precio actual: ${datos_precio.get('precio_actual', 'N/A')}")
            cambio = datos_precio.get('cambio_porcentual', 0)
            if cambio != 0:
                informe.append(f"Cambio: {cambio:+.2f}%")
    informe.append("")
    
    # Datos Actuales
    informe.append("DATOS ACTUALES")
    informe.append("-" * 70)
    if datos_precio and not datos_precio.get('error'):
        informe.append(formatear_datos_para_informe(datos_precio))
    else:
        informe.append("No se pudieron obtener datos actuales")
    informe.append("")
    
    # Información de la Empresa
    if datos_empresa and not datos_empresa.get('error'):
        informe.append("INFORMACIÓN DE LA EMPRESA")
        informe.append("-" * 70)
        informe.append(f"Nombre: {datos_empresa.get('nombre', 'N/A')}")
        informe.append(f"Sector: {datos_empresa.get('sector', 'N/A')}")
        informe.append(f"Industria: {datos_empresa.get('industria', 'N/A')}")
        if datos_empresa.get('capitalizacion'):
            informe.append(f"Capitalización de Mercado: ${datos_empresa['capitalizacion']:,.0f}")
        if datos_empresa.get('pe_ratio'):
            informe.append(f"P/E Ratio: {datos_empresa['pe_ratio']:.2f}")
        if datos_empresa.get('dividend_yield'):
            informe.append(f"Dividend Yield: {datos_empresa['dividend_yield']*100:.2f}%")
        informe.append("")
    
    # Datos Históricos
    if datos_historico and not datos_historico.get('error'):
        informe.append("DATOS HISTÓRICOS")
        informe.append("-" * 70)
        informe.append(f"Periodo: {datos_historico.get('fecha_inicio', 'N/A')} a {datos_historico.get('fecha_fin', 'N/A')}")
        informe.append(f"Días de datos: {datos_historico.get('dias_datos', 0)}")
        informe.append(f"Precio mínimo: ${datos_historico.get('precio_minimo', 'N/A')}")
        informe.append(f"Precio máximo: ${datos_historico.get('precio_maximo', 'N/A')}")
        informe.append(f"Precio promedio: ${datos_historico.get('precio_promedio', 'N/A')}")
        informe.append("")
    
    # Análisis Técnico
    if analisis and not analisis.get('error'):
        informe.append("ANÁLISIS TÉCNICO")
        informe.append("-" * 70)
        indicadores = analisis.get('indicadores', {})
        if indicadores:
            informe.append(f"Tendencia: {analisis.get('tendencia', 'N/A')}")
            informe.append(f"RSI: {indicadores.get('rsi', 'N/A')}")
            informe.append(f"Volatilidad Anual: {indicadores.get('volatilidad_anual', 'N/A')}%")
            informe.append(f"SMA 20: ${indicadores.get('sma_20', 'N/A')}")
            informe.append(f"SMA 50: ${indicadores.get('sma_50', 'N/A')}")
        
        señales = analisis.get('señales', [])
        if señales:
            informe.append("\nSeñales detectadas:")
            for señal in señales:
                informe.append(f"  • {señal}")
        informe.append("")
    
    # Recomendación
    if recomendacion and not recomendacion.get('error'):
        informe.append("RECOMENDACIÓN")
        informe.append("-" * 70)
        informe.append(f"Recomendación: {recomendacion.get('recomendacion', 'N/A')}")
        informe.append(f"Justificación: {recomendacion.get('justificacion', 'N/A')}")
        informe.append("")
    
    # Pie de página
    informe.append("=" * 70)
    informe.append("Este informe fue generado automáticamente.")
    informe.append("Los datos provienen de Yahoo Finance.")
    informe.append("Este informe no constituye asesoramiento financiero.")
    informe.append("=" * 70)
    
    return "\n".join(informe)


def generar_informe_pdf(symbol: str, datos_precio: Dict[str, Any],
                        datos_historico: Optional[Dict[str, Any]] = None,
                        datos_empresa: Optional[Dict[str, Any]] = None,
                        analisis: Optional[Dict[str, Any]] = None,
                        recomendacion: Optional[Dict[str, Any]] = None,
                        resumen_ia: Optional[str] = None,
                        ruta: str = None) -> str:
    """
    Genera un informe financiero en formato PDF
    
    Args:
        symbol: Símbolo del ticker
        datos_precio: Datos de precio actual
        datos_historico: Datos históricos (opcional)
        datos_empresa: Información de la empresa (opcional)
        analisis: Análisis técnico (opcional)
        recomendacion: Recomendación (opcional)
        resumen_ia: Resumen generado por IA (opcional)
        ruta: Ruta donde guardar el PDF (opcional)
    
    Returns:
        Ruta del archivo PDF generado o mensaje de error
    """
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        
        # Generar ruta si no se proporciona
        if not ruta:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            ruta = f"informe_{symbol}_{timestamp}.pdf"
        
        # Crear documento PDF
        doc = SimpleDocTemplate(ruta, pagesize=letter)
        story = []
        styles = getSampleStyleSheet()
        
        # Estilo personalizado para título
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=16,
            textColor='darkblue',
            spaceAfter=12
        )
        
        # Título
        story.append(Paragraph(f"INFORME FINANCIERO - {symbol.upper()}", title_style))
        story.append(Paragraph(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles['Normal']))
        story.append(Spacer(1, 0.2*inch))
        
        # Resumen Ejecutivo
        story.append(Paragraph("RESUMEN EJECUTIVO", styles['Heading2']))
        if resumen_ia:
            story.append(Paragraph(resumen_ia.replace('\n', '<br/>'), styles['Normal']))
        else:
            story.append(Paragraph(f"Análisis financiero de {symbol.upper()}", styles['Normal']))
        story.append(Spacer(1, 0.2*inch))
        
        # Datos Actuales
        story.append(Paragraph("DATOS ACTUALES", styles['Heading2']))
        if datos_precio and not datos_precio.get('error'):
            texto_datos = formatear_datos_para_informe(datos_precio).replace('\n', '<br/>')
            story.append(Paragraph(texto_datos, styles['Normal']))
        story.append(Spacer(1, 0.2*inch))
        
        # Análisis Técnico
        if analisis and not analisis.get('error'):
            story.append(Paragraph("ANÁLISIS TÉCNICO", styles['Heading2']))
            indicadores = analisis.get('indicadores', {})
            if indicadores:
                texto_analisis = f"Tendencia: {analisis.get('tendencia', 'N/A')}<br/>"
                texto_analisis += f"RSI: {indicadores.get('rsi', 'N/A')}<br/>"
                texto_analisis += f"Volatilidad: {indicadores.get('volatilidad_anual', 'N/A')}%"
                story.append(Paragraph(texto_analisis, styles['Normal']))
            story.append(Spacer(1, 0.2*inch))
        
        # Recomendación
        if recomendacion and not recomendacion.get('error'):
            story.append(Paragraph("RECOMENDACIÓN", styles['Heading2']))
            texto_rec = f"{recomendacion.get('recomendacion', 'N/A')}<br/>"
            texto_rec += f"{recomendacion.get('justificacion', 'N/A')}"
            story.append(Paragraph(texto_rec, styles['Normal']))
        
        # Pie de página
        story.append(Spacer(1, 0.3*inch))
        story.append(Paragraph("Este informe fue generado automáticamente. Los datos provienen de Yahoo Finance.", 
                             styles['Italic']))
        story.append(Paragraph("Este informe no constituye asesoramiento financiero.", styles['Italic']))
        
        # Construir PDF
        doc.build(story)
        return ruta
        
    except ImportError:
        # Si reportlab no está instalado, generar solo texto
        texto = generar_informe_texto(symbol, datos_precio, datos_historico, 
                                      datos_empresa, analisis, recomendacion, resumen_ia)
        # Guardar como archivo de texto
        if not ruta:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            ruta = f"informe_{symbol}_{timestamp}.txt"
        else:
            ruta = ruta.replace('.pdf', '.txt')
        
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write(texto)
        
        return f"{ruta} (formato texto - instala reportlab para PDF)"
    
    except Exception as e:
        return f"Error al generar PDF: {str(e)}"
