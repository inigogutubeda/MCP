"""
Tema y estilos reutilizables para la interfaz gráfica
Define colores, fuentes y estilos consistentes
"""
import tkinter as tk
from tkinter import ttk


class Theme:
    """Clase para gestionar el tema de la aplicación"""
    
    # Colores principales
    PRIMARY = "#2563eb"  # Azul principal
    PRIMARY_DARK = "#1e40af"  # Azul oscuro
    PRIMARY_LIGHT = "#3b82f6"  # Azul claro
    SECONDARY = "#10b981"  # Verde (éxito)
    DANGER = "#ef4444"  # Rojo (error)
    WARNING = "#f59e0b"  # Naranja (advertencia)
    INFO = "#06b6d4"  # Cyan (información)
    
    # Colores de fondo
    BG_PRIMARY = "#ffffff"  # Blanco
    BG_SECONDARY = "#f8fafc"  # Gris muy claro
    BG_DARK = "#1e293b"  # Gris oscuro
    BG_CARD = "#ffffff"  # Fondo de tarjetas
    
    # Colores de texto
    TEXT_PRIMARY = "#1e293b"  # Gris oscuro
    TEXT_SECONDARY = "#64748b"  # Gris medio
    TEXT_LIGHT = "#94a3b8"  # Gris claro
    TEXT_WHITE = "#ffffff"  # Blanco
    
    # Colores de borde
    BORDER = "#e2e8f0"  # Gris claro
    BORDER_FOCUS = PRIMARY  # Azul cuando tiene foco
    
    # Fuentes
    FONT_FAMILY = "Segoe UI"
    FONT_SIZE_LARGE = 16
    FONT_SIZE_MEDIUM = 12
    FONT_SIZE_SMALL = 10
    FONT_SIZE_TITLE = 20
    
    @staticmethod
    def configure_style():
        """Configura el estilo de ttk"""
        style = ttk.Style()
        
        # Configurar tema
        style.theme_use('clam')
        
        # Estilo para botones primarios
        style.configure(
            'Primary.TButton',
            background=Theme.PRIMARY,
            foreground=Theme.TEXT_WHITE,
            borderwidth=0,
            focuscolor='none',
            padding=10,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM, 'bold')
        )
        style.map(
            'Primary.TButton',
            background=[('active', Theme.PRIMARY_DARK), ('pressed', Theme.PRIMARY_DARK)]
        )
        
        # Estilo para botones secundarios
        style.configure(
            'Secondary.TButton',
            background=Theme.BG_SECONDARY,
            foreground=Theme.TEXT_PRIMARY,
            borderwidth=1,
            relief='solid',
            padding=8,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)
        )
        style.map(
            'Secondary.TButton',
            background=[('active', Theme.BORDER), ('pressed', Theme.BG_SECONDARY)]
        )
        
        # Estilo para botones de éxito
        style.configure(
            'Success.TButton',
            background=Theme.SECONDARY,
            foreground=Theme.TEXT_WHITE,
            borderwidth=0,
            padding=10,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM, 'bold')
        )
        style.map(
            'Success.TButton',
            background=[('active', '#059669'), ('pressed', '#047857')]
        )
        
        # Estilo para frames de tarjeta
        style.configure(
            'Card.TFrame',
            background=Theme.BG_CARD,
            relief='flat',
            borderwidth=1
        )
        
        # Estilo para labels de título
        style.configure(
            'Title.TLabel',
            background=Theme.BG_PRIMARY,
            foreground=Theme.TEXT_PRIMARY,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_TITLE, 'bold'),
            padding=10
        )
        
        # Estilo para labels de subtítulo
        style.configure(
            'Subtitle.TLabel',
            background=Theme.BG_PRIMARY,
            foreground=Theme.TEXT_SECONDARY,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM),
            padding=5
        )
        
        # Estilo para notebook (pestañas)
        style.configure(
            'TNotebook',
            background=Theme.BG_SECONDARY,
            borderwidth=0
        )
        style.configure(
            'TNotebook.Tab',
            background=Theme.BG_SECONDARY,
            foreground=Theme.TEXT_SECONDARY,
            padding=[20, 10],
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)
        )
        style.map(
            'TNotebook.Tab',
            background=[('selected', Theme.BG_PRIMARY), ('active', Theme.BORDER)],
            foreground=[('selected', Theme.PRIMARY), ('active', Theme.TEXT_PRIMARY)]
        )
        
        # Estilo para entries
        style.configure(
            'TEntry',
            fieldbackground=Theme.BG_PRIMARY,
            borderwidth=1,
            relief='solid',
            padding=8,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM)
        )
        style.map(
            'TEntry',
            bordercolor=[('focus', Theme.BORDER_FOCUS)],
            lightcolor=[('focus', Theme.BORDER_FOCUS)],
            darkcolor=[('focus', Theme.BORDER_FOCUS)]
        )
        
        return style


def create_card_frame(parent, padding=15):
    """Crea un frame con estilo de tarjeta"""
    card = ttk.Frame(parent, style='Card.TFrame', padding=padding)
    return card


def create_primary_button(parent, text, command=None):
    """Crea un botón con estilo primario"""
    btn = ttk.Button(parent, text=text, command=command, style='Primary.TButton')
    return btn


def create_secondary_button(parent, text, command=None):
    """Crea un botón con estilo secundario"""
    btn = ttk.Button(parent, text=text, command=command, style='Secondary.TButton')
    return btn


def create_success_button(parent, text, command=None):
    """Crea un botón con estilo de éxito"""
    btn = ttk.Button(parent, text=text, command=command, style='Success.TButton')
    return btn


def create_title_label(parent, text):
    """Crea un label con estilo de título"""
    label = ttk.Label(parent, text=text, style='Title.TLabel')
    return label


def create_subtitle_label(parent, text):
    """Crea un label con estilo de subtítulo"""
    label = ttk.Label(parent, text=text, style='Subtitle.TLabel')
    return label


# Iconos usando Unicode/Emojis
ICONS = {
    'currency': '💱',
    'interest': '📊',
    'future': '📈',
    'rate': '🔄',
    'market': '💹',
    'ai': '🤖',
    'report': '📄',
    'history': '📋',
    'home': '🏠',
    'check': '✅',
    'error': '❌',
    'warning': '⚠️',
    'info': 'ℹ️',
    'loading': '⏳',
    'arrow_right': '→',
    'arrow_down': '↓',
    'user': '👤',
    'server': '🖥️',
    'data': '📊',
    'api': '🌐',
    'result': '✨'
}
