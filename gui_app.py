"""
Interfaz Gráfica - Calculadora Financiera MCP
Aplicación de escritorio con tkinter para usar las herramientas financieras
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
from datetime import datetime
import csv
import threading
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
from mcp_client import get_client
from ui_theme import Theme, ICONS, create_card_frame, create_primary_button, create_secondary_button, create_title_label, create_subtitle_label
from mcp_flow_visualizer import MCPFlowVisualizer


class FinanzasApp:
    """Aplicación principal de la calculadora financiera"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora Financiera MCP")
        self.root.geometry("1000x750")
        self.root.configure(bg=Theme.BG_SECONDARY)
        
        # Configurar tema
        self.style = Theme.configure_style()
        
        # Cliente MCP
        self.client = get_client()
        
        # Historial de operaciones
        self.historial = []
        
        # Variables para feedback visual
        self.loading_labels = {}
        
        # Crear notebook con pestañas
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Crear pestañas (inicio primero)
        self.create_dashboard_tab()
        self.create_currency_tab()
        self.create_interest_tab()
        self.create_future_value_tab()
        self.create_rate_conversion_tab()
        self.create_market_data_tab()
        self.create_ai_analysis_tab()
        self.create_reports_tab()
        self.create_history_tab()
        
        # Barra de menú
        self.create_menu()
    
    def create_dashboard_tab(self):
        """Crea la pestaña de inicio/dashboard"""
        frame = ttk.Frame(self.notebook, padding="20")
        frame.configure(style='Card.TFrame')
        self.notebook.add(frame, text=f"{ICONS['home']} Inicio")
        
        # Título de bienvenida
        welcome_title = create_title_label(frame, f"{ICONS['home']} Bienvenido a Calculadora Financiera MCP")
        welcome_title.pack(pady=(0, 10))
        
        welcome_text = create_subtitle_label(
            frame, 
            "Herramientas financieras potentes con análisis de IA integrado"
        )
        welcome_text.pack(pady=(0, 30))
        
        # Accesos rápidos
        quick_access_frame = create_card_frame(frame, padding=20)
        quick_access_frame.pack(pady=10, fill=tk.X)
        
        quick_title = create_subtitle_label(quick_access_frame, "Accesos Rápidos")
        quick_title.pack(anchor=tk.W, pady=(0, 15))
        
        quick_buttons_frame = ttk.Frame(quick_access_frame)
        quick_buttons_frame.pack(fill=tk.X)
        
        # Botones de acceso rápido
        quick_tools = [
            (f"{ICONS['currency']} Conversión", lambda: self.notebook.select(1)),
            (f"{ICONS['market']} Datos Mercado", lambda: self.notebook.select(5)),
            (f"{ICONS['ai']} Análisis IA", lambda: self.notebook.select(6)),
            (f"{ICONS['report']} Informes", lambda: self.notebook.select(7))
        ]
        
        for i, (text, cmd) in enumerate(quick_tools):
            btn = create_primary_button(quick_buttons_frame, text, cmd)
            btn.grid(row=0, column=i, padx=10, pady=5, sticky=tk.EW)
            quick_buttons_frame.columnconfigure(i, weight=1)
        
        # Estadísticas recientes
        stats_frame = create_card_frame(frame, padding=20)
        stats_frame.pack(pady=10, fill=tk.X)
        
        stats_title = create_subtitle_label(stats_frame, "Actividad Reciente")
        stats_title.pack(anchor=tk.W, pady=(0, 15))
        
        self.recent_activity = scrolledtext.ScrolledText(
            stats_frame, height=8, wrap=tk.WORD,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_SMALL),
            bg=Theme.BG_PRIMARY, fg=Theme.TEXT_SECONDARY,
            relief='flat', borderwidth=1
        )
        self.recent_activity.pack(fill=tk.BOTH, expand=True)
        self.recent_activity.insert(tk.END, "Tus operaciones recientes aparecerán aquí...\n")
        self.recent_activity.config(state=tk.DISABLED)
        
        # Sección de flujo MCP
        flow_frame = create_card_frame(frame, padding=20)
        flow_frame.pack(pady=10, fill=tk.BOTH, expand=True)
        
        flow_title = create_subtitle_label(flow_frame, f"{ICONS['info']} ¿Cómo funciona MCP?")
        flow_title.pack(anchor=tk.W, pady=(0, 15))
        
        # Descripción
        flow_desc = ttk.Label(
            flow_frame,
            text="MCP (Model Context Protocol) conecta la interfaz con módulos especializados a través de un servidor central.",
            foreground=Theme.TEXT_SECONDARY,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_SMALL),
            wraplength=700,
            justify=tk.LEFT
        )
        flow_desc.pack(anchor=tk.W, pady=(0, 15))
        
        # Visualizador de flujo
        self.flow_visualizer = MCPFlowVisualizer(flow_frame)
        self.flow_visualizer.create_visualization()
    
    def create_menu(self):
        """Crea la barra de menú"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Archivo", menu=file_menu)
        file_menu.add_command(label="Exportar Historial a CSV...", command=self.export_history)
        file_menu.add_separator()
        file_menu.add_command(label="Salir", command=self.root.quit)
    
    def create_currency_tab(self):
        """Crea la pestaña de conversión de moneda"""
        frame = ttk.Frame(self.notebook, padding="20")
        frame.configure(style='Card.TFrame')
        self.notebook.add(frame, text=f"{ICONS['currency']} Conversión de Moneda")
        
        # Título
        title = create_title_label(frame, f"{ICONS['currency']} Conversión de Moneda")
        title.pack(pady=(0, 10))
        
        subtitle = create_subtitle_label(frame, "Convierte cantidades entre diferentes monedas usando tasas de cambio")
        subtitle.pack(pady=(0, 20))
        
        # Campos de entrada
        input_frame = ttk.Frame(frame)
        input_frame.pack(pady=20, fill=tk.X)
        
        ttk.Label(input_frame, text="Cantidad:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        self.currency_amount = ttk.Entry(input_frame, width=20)
        self.currency_amount.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Moneda Origen:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.currency_from = ttk.Entry(input_frame, width=20)
        self.currency_from.grid(row=1, column=1, padx=5, pady=5)
        self.currency_from.insert(0, "USD")
        
        ttk.Label(input_frame, text="Moneda Destino:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
        self.currency_to = ttk.Entry(input_frame, width=20)
        self.currency_to.grid(row=2, column=1, padx=5, pady=5)
        self.currency_to.insert(0, "MXN")
        
        ttk.Label(input_frame, text="Tasa de Cambio:").grid(row=3, column=0, sticky=tk.W, padx=5, pady=5)
        self.currency_rate = ttk.Entry(input_frame, width=20)
        self.currency_rate.grid(row=3, column=1, padx=5, pady=5)
        self.currency_rate.insert(0, "20.5")
        
        # Botón calcular
        calc_btn = create_primary_button(frame, f"{ICONS['check']} Calcular Conversión", self.calculate_currency)
        calc_btn.pack(pady=15)
        
        # Frame para resultado con estilo de tarjeta
        result_card = create_card_frame(frame, padding=15)
        result_card.pack(pady=10, fill=tk.BOTH, expand=True)
        
        result_label = create_subtitle_label(result_card, "Resultado:")
        result_label.pack(anchor=tk.W, pady=(0, 10))
        
        # Resultado
        self.currency_result = scrolledtext.ScrolledText(result_card, height=8, width=60, wrap=tk.WORD,
                                                         font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM),
                                                         bg=Theme.BG_PRIMARY, fg=Theme.TEXT_PRIMARY,
                                                         relief='flat', borderwidth=1)
        self.currency_result.pack(fill=tk.BOTH, expand=True)
        
        # Label para loading
        self.loading_labels['currency'] = ttk.Label(result_card, text="", foreground=Theme.PRIMARY)
    
    def create_interest_tab(self):
        """Crea la pestaña de interés simple"""
        frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(frame, text=f"{ICONS['interest']} Interés Simple")
        
        title = create_title_label(frame, f"{ICONS['interest']} Cálculo de Interés Simple")
        title.pack(pady=(0, 10))
        
        subtitle = create_subtitle_label(frame, "Calcula el interés simple usando la fórmula: I = P × r × t")
        subtitle.pack(pady=(0, 20))
        
        # Card para inputs
        input_card = create_card_frame(frame, padding=20)
        input_card.pack(pady=10, fill=tk.X)
        
        input_frame = ttk.Frame(input_card)
        input_frame.pack(fill=tk.X)
        
        ttk.Label(input_frame, text="Capital Inicial ($):", font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)).grid(row=0, column=0, sticky=tk.W, padx=10, pady=10)
        self.interest_capital = ttk.Entry(input_frame, width=25, font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        self.interest_capital.grid(row=0, column=1, padx=10, pady=10)
        
        ttk.Label(input_frame, text="Tasa de Interés (% anual):", font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)).grid(row=1, column=0, sticky=tk.W, padx=10, pady=10)
        self.interest_rate = ttk.Entry(input_frame, width=25, font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        self.interest_rate.grid(row=1, column=1, padx=10, pady=10)
        ttk.Label(input_frame, text="(ej: 5 para 5%)", foreground=Theme.TEXT_SECONDARY, font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_SMALL)).grid(row=1, column=2, padx=5)
        
        ttk.Label(input_frame, text="Tiempo (años):", font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)).grid(row=2, column=0, sticky=tk.W, padx=10, pady=10)
        self.interest_time = ttk.Entry(input_frame, width=25, font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        self.interest_time.grid(row=2, column=1, padx=10, pady=10)
        
        calc_btn = create_primary_button(frame, f"{ICONS['check']} Calcular Interés Simple", self.calculate_interest)
        calc_btn.pack(pady=15)
        
        # Card para resultado
        result_card = create_card_frame(frame, padding=15)
        result_card.pack(pady=10, fill=tk.BOTH, expand=True)
        
        result_label = create_subtitle_label(result_card, "Resultado:")
        result_label.pack(anchor=tk.W, pady=(0, 10))
        
        self.interest_result = scrolledtext.ScrolledText(result_card, height=8, width=60, wrap=tk.WORD,
                                                         font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM),
                                                         bg=Theme.BG_PRIMARY, fg=Theme.TEXT_PRIMARY,
                                                         relief='flat', borderwidth=1)
        self.interest_result.pack(fill=tk.BOTH, expand=True)
        
        self.loading_labels['interest'] = ttk.Label(result_card, text="", foreground=Theme.PRIMARY)
    
    def create_future_value_tab(self):
        """Crea la pestaña de valor futuro con gráfico"""
        frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(frame, text=f"{ICONS['future']} Valor Futuro")
        
        title = create_title_label(frame, f"{ICONS['future']} Cálculo de Valor Futuro (Interés Compuesto)")
        title.pack(pady=(0, 10))
        
        subtitle = create_subtitle_label(frame, "Calcula el valor futuro con interés compuesto: VF = P × (1 + r)^t")
        subtitle.pack(pady=(0, 20))
        
        # Card para inputs
        input_card = create_card_frame(frame, padding=20)
        input_card.pack(pady=10, fill=tk.X)
        
        input_frame = ttk.Frame(input_card)
        input_frame.pack(fill=tk.X)
        
        ttk.Label(input_frame, text="Capital Inicial ($):", font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)).grid(row=0, column=0, sticky=tk.W, padx=10, pady=10)
        self.fv_capital = ttk.Entry(input_frame, width=25, font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        self.fv_capital.grid(row=0, column=1, padx=10, pady=10)
        
        ttk.Label(input_frame, text="Tasa de Interés (% anual):", font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)).grid(row=1, column=0, sticky=tk.W, padx=10, pady=10)
        self.fv_rate = ttk.Entry(input_frame, width=25, font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        self.fv_rate.grid(row=1, column=1, padx=10, pady=10)
        ttk.Label(input_frame, text="(ej: 10 para 10%)", foreground=Theme.TEXT_SECONDARY, font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_SMALL)).grid(row=1, column=2, padx=5)
        
        ttk.Label(input_frame, text="Tiempo (años):", font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)).grid(row=2, column=0, sticky=tk.W, padx=10, pady=10)
        self.fv_time = ttk.Entry(input_frame, width=25, font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        self.fv_time.grid(row=2, column=1, padx=10, pady=10)
        
        calc_btn = create_primary_button(frame, f"{ICONS['check']} Calcular Valor Futuro", self.calculate_future_value)
        calc_btn.pack(pady=15)
        
        # Frame para resultado y gráfico
        result_frame = ttk.Frame(frame)
        result_frame.pack(pady=10, fill=tk.BOTH, expand=True)
        
        # Resultado en card
        result_card = create_card_frame(result_frame, padding=15)
        result_card.pack(side=tk.LEFT, padx=5, fill=tk.BOTH, expand=True)
        
        result_label = create_subtitle_label(result_card, "Resultado:")
        result_label.pack(anchor=tk.W, pady=(0, 10))
        
        self.fv_result = scrolledtext.ScrolledText(result_card, height=6, width=40, wrap=tk.WORD,
                                                   font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM),
                                                   bg=Theme.BG_PRIMARY, fg=Theme.TEXT_PRIMARY,
                                                   relief='flat', borderwidth=1)
        self.fv_result.pack(fill=tk.BOTH, expand=True)
        
        # Frame para el gráfico en card
        graph_card = create_card_frame(result_frame, padding=15)
        graph_card.pack(side=tk.RIGHT, padx=5, fill=tk.BOTH, expand=True)
        
        graph_label = create_subtitle_label(graph_card, "Gráfico de Crecimiento:")
        graph_label.pack(anchor=tk.W, pady=(0, 10))
        
        self.fv_graph_frame = ttk.Frame(graph_card)
        self.fv_graph_frame.pack(fill=tk.BOTH, expand=True)
        self.fv_canvas = None
    
    def create_rate_conversion_tab(self):
        """Crea la pestaña de conversión de tasa"""
        frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(frame, text=f"{ICONS['rate']} Conversión de Tasa")
        
        title = create_title_label(frame, f"{ICONS['rate']} Conversión de Tasa de Interés")
        title.pack(pady=(0, 10))
        
        subtitle = create_subtitle_label(frame, "Convierte tasas de interés entre diferentes periodos (anual, mensual, diario)")
        subtitle.pack(pady=(0, 20))
        
        # Card para inputs
        input_card = create_card_frame(frame, padding=20)
        input_card.pack(pady=10, fill=tk.X)
        
        input_frame = ttk.Frame(input_card)
        input_frame.pack(fill=tk.X)
        
        ttk.Label(input_frame, text="Tasa de Interés (%):", font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)).grid(row=0, column=0, sticky=tk.W, padx=10, pady=10)
        self.rate_value = ttk.Entry(input_frame, width=25, font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        self.rate_value.grid(row=0, column=1, padx=10, pady=10)
        ttk.Label(input_frame, text="(ej: 12 para 12%)", foreground=Theme.TEXT_SECONDARY, font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_SMALL)).grid(row=0, column=2, padx=5)
        
        ttk.Label(input_frame, text="Periodo Origen:", font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)).grid(row=1, column=0, sticky=tk.W, padx=10, pady=10)
        self.rate_from = ttk.Combobox(input_frame, width=22, values=["anual", "mensual", "diario"], font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        self.rate_from.grid(row=1, column=1, padx=10, pady=10)
        self.rate_from.set("anual")
        
        ttk.Label(input_frame, text="Periodo Destino:", font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)).grid(row=2, column=0, sticky=tk.W, padx=10, pady=10)
        self.rate_to = ttk.Combobox(input_frame, width=22, values=["anual", "mensual", "diario"], font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        self.rate_to.grid(row=2, column=1, padx=10, pady=10)
        self.rate_to.set("mensual")
        
        calc_btn = create_primary_button(frame, f"{ICONS['check']} Convertir Tasa", self.convert_rate)
        calc_btn.pack(pady=15)
        
        # Card para resultado
        result_card = create_card_frame(frame, padding=15)
        result_card.pack(pady=10, fill=tk.BOTH, expand=True)
        
        result_label = create_subtitle_label(result_card, "Resultado:")
        result_label.pack(anchor=tk.W, pady=(0, 10))
        
        self.rate_result = scrolledtext.ScrolledText(result_card, height=8, width=60, wrap=tk.WORD,
                                                     font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM),
                                                     bg=Theme.BG_PRIMARY, fg=Theme.TEXT_PRIMARY,
                                                     relief='flat', borderwidth=1)
        self.rate_result.pack(fill=tk.BOTH, expand=True)
        
        self.loading_labels['rate'] = ttk.Label(result_card, text="", foreground=Theme.PRIMARY)
    
    def create_market_data_tab(self):
        """Crea la pestaña de datos de mercado"""
        frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(frame, text=f"{ICONS['market']} Datos de Mercado")
        
        title = create_title_label(frame, f"{ICONS['market']} Datos de Mercado - Yahoo Finance")
        title.pack(pady=(0, 10))
        
        subtitle = create_subtitle_label(frame, "Obtén precios actuales e históricos de acciones y criptomonedas")
        subtitle.pack(pady=(0, 20))
        
        # Card para inputs
        input_card = create_card_frame(frame, padding=20)
        input_card.pack(pady=10, fill=tk.X)
        
        input_frame = ttk.Frame(input_card)
        input_frame.pack(fill=tk.X)
        
        ttk.Label(input_frame, text="Símbolo:", font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)).grid(row=0, column=0, sticky=tk.W, padx=10, pady=10)
        self.market_symbol = ttk.Entry(input_frame, width=25, font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        self.market_symbol.grid(row=0, column=1, padx=10, pady=10)
        self.market_symbol.insert(0, "AAPL")
        ttk.Label(input_frame, text="(ej: AAPL, TSLA, BTC-USD)", foreground=Theme.TEXT_SECONDARY, font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_SMALL)).grid(row=0, column=2, padx=5)
        
        ttk.Label(input_frame, text="Periodo:", font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)).grid(row=1, column=0, sticky=tk.W, padx=10, pady=10)
        self.market_period = ttk.Combobox(input_frame, width=22, values=["1d", "5d", "1mo", "3mo", "6mo", "1y", "2y", "5y"], font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        self.market_period.grid(row=1, column=1, padx=10, pady=10)
        self.market_period.set("1mo")
        
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=15)
        create_primary_button(btn_frame, f"{ICONS['check']} Obtener Precio Actual", self.get_current_price).pack(side=tk.LEFT, padx=5)
        create_primary_button(btn_frame, f"{ICONS['data']} Obtener Histórico", self.get_historical_data).pack(side=tk.LEFT, padx=5)
        
        # Resultado y gráfico
        result_frame = ttk.Frame(frame)
        result_frame.pack(pady=10, fill=tk.BOTH, expand=True)
        
        # Resultado en card
        result_card = create_card_frame(result_frame, padding=15)
        result_card.pack(side=tk.LEFT, padx=5, fill=tk.BOTH, expand=True)
        
        result_label = create_subtitle_label(result_card, "Datos:")
        result_label.pack(anchor=tk.W, pady=(0, 10))
        
        self.market_result = scrolledtext.ScrolledText(result_card, height=10, width=50, wrap=tk.WORD,
                                                       font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM),
                                                       bg=Theme.BG_PRIMARY, fg=Theme.TEXT_PRIMARY,
                                                       relief='flat', borderwidth=1)
        self.market_result.pack(fill=tk.BOTH, expand=True)
        
        # Gráfico en card
        graph_card = create_card_frame(result_frame, padding=15)
        graph_card.pack(side=tk.RIGHT, padx=5, fill=tk.BOTH, expand=True)
        
        graph_label = create_subtitle_label(graph_card, "Gráfico:")
        graph_label.pack(anchor=tk.W, pady=(0, 10))
        
        self.market_graph_frame = ttk.Frame(graph_card)
        self.market_graph_frame.pack(fill=tk.BOTH, expand=True)
        self.market_canvas = None
        
        self.loading_labels['market'] = ttk.Label(result_card, text="", foreground=Theme.PRIMARY)
    
    def create_ai_analysis_tab(self):
        """Crea la pestaña de análisis de IA"""
        frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(frame, text=f"{ICONS['ai']} Análisis de IA")
        
        title = create_title_label(frame, f"{ICONS['ai']} Análisis de IA - Tendencias y Recomendaciones")
        title.pack(pady=(0, 10))
        
        subtitle = create_subtitle_label(frame, "Analiza tendencias de precios, calcula indicadores técnicos y obtén recomendaciones")
        subtitle.pack(pady=(0, 20))
        
        # Card para inputs
        input_card = create_card_frame(frame, padding=20)
        input_card.pack(pady=10, fill=tk.X)
        
        input_frame = ttk.Frame(input_card)
        input_frame.pack(fill=tk.X)
        
        ttk.Label(input_frame, text="Símbolo:", font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)).grid(row=0, column=0, sticky=tk.W, padx=10, pady=10)
        self.ai_symbol = ttk.Entry(input_frame, width=25, font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        self.ai_symbol.grid(row=0, column=1, padx=10, pady=10)
        self.ai_symbol.insert(0, "AAPL")
        
        ttk.Label(input_frame, text="Periodo:", font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)).grid(row=1, column=0, sticky=tk.W, padx=10, pady=10)
        self.ai_period = ttk.Combobox(input_frame, width=22, values=["1mo", "3mo", "6mo", "1y", "2y"], font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        self.ai_period.grid(row=1, column=1, padx=10, pady=10)
        self.ai_period.set("3mo")
        
        analyze_btn = create_primary_button(frame, f"{ICONS['ai']} Analizar", self.analyze_trend)
        analyze_btn.pack(pady=15)
        
        # Card para resultado
        result_card = create_card_frame(frame, padding=15)
        result_card.pack(pady=10, fill=tk.BOTH, expand=True)
        
        result_label = create_subtitle_label(result_card, "Análisis y Recomendaciones:")
        result_label.pack(anchor=tk.W, pady=(0, 10))
        
        self.ai_result = scrolledtext.ScrolledText(result_card, height=20, width=80, wrap=tk.WORD,
                                                   font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM),
                                                   bg=Theme.BG_PRIMARY, fg=Theme.TEXT_PRIMARY,
                                                   relief='flat', borderwidth=1)
        self.ai_result.pack(fill=tk.BOTH, expand=True)
        
        self.loading_labels['ai'] = ttk.Label(result_card, text="", foreground=Theme.PRIMARY)
    
    def create_reports_tab(self):
        """Crea la pestaña de informes"""
        frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(frame, text=f"{ICONS['report']} Informes")
        
        title = create_title_label(frame, f"{ICONS['report']} Generador de Informes Financieros")
        title.pack(pady=(0, 10))
        
        subtitle = create_subtitle_label(frame, "Genera informes completos con datos, análisis y recomendaciones")
        subtitle.pack(pady=(0, 20))
        
        # Card para inputs
        input_card = create_card_frame(frame, padding=20)
        input_card.pack(pady=10, fill=tk.X)
        
        input_frame = ttk.Frame(input_card)
        input_frame.pack(fill=tk.X)
        
        ttk.Label(input_frame, text="Símbolo:", font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)).grid(row=0, column=0, sticky=tk.W, padx=10, pady=10)
        self.report_symbol = ttk.Entry(input_frame, width=25, font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        self.report_symbol.grid(row=0, column=1, padx=10, pady=10)
        self.report_symbol.insert(0, "AAPL")
        
        ttk.Label(input_frame, text="Periodo:", font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)).grid(row=1, column=0, sticky=tk.W, padx=10, pady=10)
        self.report_period = ttk.Combobox(input_frame, width=22, values=["1mo", "3mo", "6mo", "1y"], font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        self.report_period.grid(row=1, column=1, padx=10, pady=10)
        self.report_period.set("3mo")
        
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=15)
        create_primary_button(btn_frame, f"{ICONS['report']} Generar Informe", self.generate_report).pack(side=tk.LEFT, padx=5)
        create_secondary_button(btn_frame, f"{ICONS['check']} Exportar a Archivo", self.export_report).pack(side=tk.LEFT, padx=5)
        
        # Card para resultado
        result_card = create_card_frame(frame, padding=15)
        result_card.pack(pady=10, fill=tk.BOTH, expand=True)
        
        result_label = create_subtitle_label(result_card, "Informe:")
        result_label.pack(anchor=tk.W, pady=(0, 10))
        
        self.report_result = scrolledtext.ScrolledText(result_card, height=20, width=80, wrap=tk.WORD,
                                                       font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM),
                                                       bg=Theme.BG_PRIMARY, fg=Theme.TEXT_PRIMARY,
                                                       relief='flat', borderwidth=1)
        self.report_result.pack(fill=tk.BOTH, expand=True)
        
        self.loading_labels['report'] = ttk.Label(result_card, text="", foreground=Theme.PRIMARY)
    
    def create_history_tab(self):
        """Crea la pestaña de historial"""
        frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(frame, text=f"{ICONS['history']} Historial")
        
        title = create_title_label(frame, f"{ICONS['history']} Historial de Operaciones")
        title.pack(pady=(0, 10))
        
        subtitle = create_subtitle_label(frame, "Revisa todas tus operaciones anteriores y exporta los datos")
        subtitle.pack(pady=(0, 20))
        
        # Botones
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=10)
        
        create_secondary_button(btn_frame, f"{ICONS['warning']} Limpiar Historial", self.clear_history).pack(side=tk.LEFT, padx=5)
        create_primary_button(btn_frame, f"{ICONS['check']} Exportar a CSV", self.export_history).pack(side=tk.LEFT, padx=5)
        
        # Card para historial
        history_card = create_card_frame(frame, padding=15)
        history_card.pack(pady=10, fill=tk.BOTH, expand=True)
        
        # Lista de historial
        self.history_text = scrolledtext.ScrolledText(history_card, height=25, width=80, wrap=tk.WORD,
                                                      font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM),
                                                      bg=Theme.BG_PRIMARY, fg=Theme.TEXT_PRIMARY,
                                                      relief='flat', borderwidth=1)
        self.history_text.pack(fill=tk.BOTH, expand=True)
        self.history_text.insert(tk.END, "Historial de operaciones aparecerá aquí...\n")
    
    def add_to_history(self, operation_type: str, params: dict, result: str):
        """Agrega una operación al historial"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = {
            "timestamp": timestamp,
            "type": operation_type,
            "params": params,
            "result": result
        }
        self.historial.append(entry)
        
        # Actualizar visualización
        self.history_text.insert(tk.END, f"\n[{timestamp}] {operation_type}\n")
        self.history_text.insert(tk.END, f"Parámetros: {params}\n")
        self.history_text.insert(tk.END, f"Resultado: {result[:100]}...\n")
        self.history_text.insert(tk.END, "-" * 80 + "\n")
        self.history_text.see(tk.END)
        
        # Actualizar actividad reciente en dashboard
        self.update_recent_activity()
    
    def update_recent_activity(self):
        """Actualiza la sección de actividad reciente en el dashboard"""
        if hasattr(self, 'recent_activity'):
            self.recent_activity.config(state=tk.NORMAL)
            self.recent_activity.delete(1.0, tk.END)
            
            if self.historial:
                # Mostrar últimas 5 operaciones
                recent = self.historial[-5:]
                for entry in reversed(recent):
                    self.recent_activity.insert(tk.END, f"[{entry['timestamp']}] {entry['type']}\n")
            else:
                self.recent_activity.insert(tk.END, "Tus operaciones recientes aparecerán aquí...\n")
            
            self.recent_activity.config(state=tk.DISABLED)
    
    def clear_history(self):
        """Limpia el historial"""
        if messagebox.askyesno("Confirmar", "¿Desea limpiar todo el historial?"):
            self.historial.clear()
            self.history_text.delete(1.0, tk.END)
            self.history_text.insert(tk.END, "Historial limpiado.\n")
    
    def export_history(self):
        """Exporta el historial a CSV"""
        if not self.historial:
            messagebox.showwarning("Advertencia", "No hay operaciones en el historial para exportar.")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow(["Fecha/Hora", "Tipo de Operación", "Parámetros", "Resultado"])
                    for entry in self.historial:
                        writer.writerow([
                            entry["timestamp"],
                            entry["type"],
                            str(entry["params"]),
                            entry["result"][:500]  # Limitar longitud
                        ])
                messagebox.showinfo("Éxito", f"Historial exportado a {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo exportar: {str(e)}")
    
    def calculate_currency(self):
        """Calcula la conversión de moneda"""
        try:
            cantidad = float(self.currency_amount.get())
            moneda_origen = self.currency_from.get().strip().upper()
            moneda_destino = self.currency_to.get().strip().upper()
            tasa = float(self.currency_rate.get())
            
            def do_calculation():
                result = self.client.convertir_moneda(cantidad, moneda_origen, moneda_destino, tasa)
                self.root.after(0, lambda: self.show_result(self.currency_result, result, 'currency'))
                self.root.after(0, lambda: self.add_to_history(
                    "Conversión de Moneda",
                    {"cantidad": cantidad, "origen": moneda_origen, "destino": moneda_destino, "tasa": tasa},
                    result
                ))
            
            threading.Thread(target=do_calculation, daemon=True).start()
            self.currency_result.delete(1.0, tk.END)
            self.currency_result.insert(tk.END, f"{ICONS['loading']} Calculando...\n")
            if 'currency' in self.loading_labels:
                self.loading_labels['currency'].pack(pady=5)
                self.loading_labels['currency'].config(text=f"{ICONS['loading']} Procesando...")
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
    
    def calculate_interest(self):
        """Calcula el interés simple"""
        try:
            capital = float(self.interest_capital.get())
            tasa_porcentaje = float(self.interest_rate.get())
            tasa = tasa_porcentaje / 100  # Convertir a decimal
            tiempo = float(self.interest_time.get())
            
            def do_calculation():
                result = self.client.calcular_interes_simple(capital, tasa, tiempo)
                self.root.after(0, lambda: self.show_result(self.interest_result, result))
                self.root.after(0, lambda: self.add_to_history(
                    "Interés Simple",
                    {"capital": capital, "tasa": tasa_porcentaje, "tiempo": tiempo},
                    result
                ))
            
            threading.Thread(target=do_calculation, daemon=True).start()
            self.interest_result.delete(1.0, tk.END)
            self.interest_result.insert(tk.END, f"{ICONS['loading']} Calculando...\n")
            if 'interest' in self.loading_labels:
                self.loading_labels['interest'].pack(pady=5)
                self.loading_labels['interest'].config(text=f"{ICONS['loading']} Procesando...")
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
    
    def calculate_future_value(self):
        """Calcula el valor futuro y muestra gráfico"""
        try:
            capital = float(self.fv_capital.get())
            tasa_porcentaje = float(self.fv_rate.get())
            tasa = tasa_porcentaje / 100
            tiempo = float(self.fv_time.get())
            
            def do_calculation():
                result = self.client.calcular_valor_futuro(capital, tasa, tiempo)
                self.root.after(0, lambda: self.show_result(self.fv_result, result))
                self.root.after(0, lambda: self.plot_future_value(capital, tasa, tiempo))
                self.root.after(0, lambda: self.add_to_history(
                    "Valor Futuro",
                    {"capital": capital, "tasa": tasa_porcentaje, "tiempo": tiempo},
                    result
                ))
            
            threading.Thread(target=do_calculation, daemon=True).start()
            self.fv_result.delete(1.0, tk.END)
            self.fv_result.insert(tk.END, f"{ICONS['loading']} Calculando...\n")
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
    
    def plot_future_value(self, capital: float, tasa: float, tiempo: float):
        """Crea un gráfico del crecimiento del valor futuro"""
        # Limpiar gráfico anterior
        for widget in self.fv_graph_frame.winfo_children():
            widget.destroy()
        
        # Crear datos para el gráfico
        years = np.arange(0, int(tiempo) + 1, 0.5)
        values = capital * ((1 + tasa) ** years)
        
        # Crear figura
        fig, ax = plt.subplots(figsize=(4, 3))
        ax.plot(years, values, 'b-', linewidth=2, label='Valor Futuro')
        ax.axhline(y=capital, color='r', linestyle='--', label='Capital Inicial')
        ax.set_xlabel('Años')
        ax.set_ylabel('Valor ($)')
        ax.set_title('Crecimiento del Valor')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        # Integrar en tkinter
        canvas = FigureCanvasTkAgg(fig, self.fv_graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        self.fv_canvas = canvas
    
    def convert_rate(self):
        """Convierte la tasa de interés"""
        try:
            tasa_porcentaje = float(self.rate_value.get())
            tasa = tasa_porcentaje / 100
            periodo_origen = self.rate_from.get().lower()
            periodo_destino = self.rate_to.get().lower()
            
            def do_calculation():
                result = self.client.convertir_tasa(tasa, periodo_origen, periodo_destino)
                self.root.after(0, lambda: self.show_result(self.rate_result, result, 'rate'))
                self.root.after(0, lambda: self.add_to_history(
                    "Conversión de Tasa",
                    {"tasa": tasa_porcentaje, "origen": periodo_origen, "destino": periodo_destino},
                    result
                ))
            
            threading.Thread(target=do_calculation, daemon=True).start()
            self.rate_result.delete(1.0, tk.END)
            self.rate_result.insert(tk.END, f"{ICONS['loading']} Calculando...\n")
            if 'rate' in self.loading_labels:
                self.loading_labels['rate'].pack(pady=5)
                self.loading_labels['rate'].config(text=f"{ICONS['loading']} Procesando...")
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
    
    def show_result(self, widget, text: str, loading_key=None):
        """Muestra el resultado en un widget de texto"""
        widget.delete(1.0, tk.END)
        widget.insert(tk.END, text)
        if loading_key and loading_key in self.loading_labels:
            self.loading_labels[loading_key].pack_forget()
    
    def get_current_price(self):
        """Obtiene el precio actual de una acción"""
        symbol = self.market_symbol.get().strip().upper()
        if not symbol:
            messagebox.showerror("Error", "Por favor ingrese un símbolo")
            return
        
        def do_fetch():
            result = self.client.obtener_precio_accion(symbol)
            self.root.after(0, lambda: self.show_result(self.market_result, result, 'market'))
            self.root.after(0, lambda: self.add_to_history(
                "Obtener Precio",
                {"symbol": symbol},
                result
            ))
        
        threading.Thread(target=do_fetch, daemon=True).start()
        self.market_result.delete(1.0, tk.END)
        self.market_result.insert(tk.END, f"{ICONS['loading']} Obteniendo datos...\n")
        if 'market' in self.loading_labels:
            self.loading_labels['market'].pack(pady=5)
            self.loading_labels['market'].config(text=f"{ICONS['loading']} Conectando con Yahoo Finance...")
    
    def get_historical_data(self):
        """Obtiene datos históricos y muestra gráfico"""
        symbol = self.market_symbol.get().strip().upper()
        periodo = self.market_period.get()
        if not symbol:
            messagebox.showerror("Error", "Por favor ingrese un símbolo")
            return
        
        def do_fetch():
            result = self.client.obtener_historico_accion(symbol, periodo)
            self.root.after(0, lambda: self.show_result(self.market_result, result, 'market'))
            
            # Crear gráfico
            try:
                import yfinance as yf
                ticker = yf.Ticker(symbol)
                df = ticker.history(period=periodo)
                if not df.empty:
                    self.root.after(0, lambda: self.plot_historical_data(df, symbol))
            except:
                pass
            
            self.root.after(0, lambda: self.add_to_history(
                "Obtener Histórico",
                {"symbol": symbol, "periodo": periodo},
                result
            ))
        
        threading.Thread(target=do_fetch, daemon=True).start()
        self.market_result.delete(1.0, tk.END)
        self.market_result.insert(tk.END, f"{ICONS['loading']} Obteniendo datos históricos...\n")
        if 'market' in self.loading_labels:
            self.loading_labels['market'].pack(pady=5)
            self.loading_labels['market'].config(text=f"{ICONS['loading']} Descargando datos...")
    
    def plot_historical_data(self, df, symbol):
        """Crea gráfico de datos históricos"""
        for widget in self.market_graph_frame.winfo_children():
            widget.destroy()
        
        fig, ax = plt.subplots(figsize=(5, 3))
        ax.plot(df.index, df['Close'], linewidth=2, label='Precio de Cierre')
        ax.set_xlabel('Fecha')
        ax.set_ylabel('Precio ($)')
        ax.set_title(f'{symbol} - Precio Histórico')
        ax.legend()
        ax.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        canvas = FigureCanvasTkAgg(fig, self.market_graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        self.market_canvas = canvas
    
    def analyze_trend(self):
        """Analiza la tendencia de una acción"""
        symbol = self.ai_symbol.get().strip().upper()
        periodo = self.ai_period.get()
        if not symbol:
            messagebox.showerror("Error", "Por favor ingrese un símbolo")
            return
        
        def do_analysis():
            result = self.client.analizar_tendencia(symbol, periodo)
            self.root.after(0, lambda: self.show_result(self.ai_result, result, 'ai'))
            self.root.after(0, lambda: self.add_to_history(
                "Análisis de Tendencia",
                {"symbol": symbol, "periodo": periodo},
                result
            ))
        
        threading.Thread(target=do_analysis, daemon=True).start()
        self.ai_result.delete(1.0, tk.END)
        self.ai_result.insert(tk.END, f"{ICONS['loading']} Analizando...\n")
        if 'ai' in self.loading_labels:
            self.loading_labels['ai'].pack(pady=5)
            self.loading_labels['ai'].config(text=f"{ICONS['loading']} Calculando indicadores técnicos...")
    
    def generate_report(self):
        """Genera un informe financiero"""
        symbol = self.report_symbol.get().strip().upper()
        periodo = self.report_period.get()
        if not symbol:
            messagebox.showerror("Error", "Por favor ingrese un símbolo")
            return
        
        def do_generate():
            result = self.client.generar_informe_accion(symbol, periodo)
            self.root.after(0, lambda: self.show_result(self.report_result, result, 'report'))
            self.root.after(0, lambda: self.add_to_history(
                "Generar Informe",
                {"symbol": symbol, "periodo": periodo},
                result[:200] + "..." if len(result) > 200 else result
            ))
        
        threading.Thread(target=do_generate, daemon=True).start()
        self.report_result.delete(1.0, tk.END)
        self.report_result.insert(tk.END, f"{ICONS['loading']} Generando informe...\nEsto puede tomar unos momentos.\n")
        if 'report' in self.loading_labels:
            self.loading_labels['report'].pack(pady=5)
            self.loading_labels['report'].config(text=f"{ICONS['loading']} Recopilando datos y análisis...")
    
    def export_report(self):
        """Exporta el informe a un archivo"""
        content = self.report_result.get(1.0, tk.END).strip()
        if not content or "Generando informe" in content:
            messagebox.showwarning("Advertencia", "Primero genere un informe")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                messagebox.showinfo("Éxito", f"Informe exportado a {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo exportar: {str(e)}")


def main():
    """Función principal"""
    root = tk.Tk()
    app = FinanzasApp(root)
    root.mainloop()
    
    # Limpiar al cerrar
    if app.client:
        app.client.disconnect()


if __name__ == "__main__":
    main()
