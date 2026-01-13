"""
Visualizador de flujo MCP
Muestra cómo funcionan los componentes MCP de manera visual e interactiva
"""
import tkinter as tk
from tkinter import ttk
from ui_theme import Theme, ICONS
import time
import threading


class MCPFlowVisualizer:
    """Visualiza el flujo de datos en el sistema MCP"""
    
    def __init__(self, parent_frame):
        self.parent = parent_frame
        self.canvas = None
        self.components = []
        self.connections = []
        self.current_step = 0
        self.animation_running = False
        
    def create_visualization(self):
        """Crea la visualización del flujo"""
        # Crear canvas
        self.canvas = tk.Canvas(
            self.parent,
            bg=Theme.BG_PRIMARY,
            highlightthickness=0,
            width=800,
            height=500
        )
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Definir componentes del flujo
        self.components = [
            {
                'id': 'user',
                'name': 'Usuario',
                'icon': ICONS['user'],
                'x': 100,
                'y': 250,
                'color': Theme.PRIMARY,
                'description': 'Ingresa datos en la interfaz'
            },
            {
                'id': 'gui',
                'name': 'Interfaz\nGráfica',
                'icon': '🖥️',
                'x': 250,
                'y': 250,
                'color': Theme.PRIMARY_LIGHT,
                'description': 'Recibe y valida los datos'
            },
            {
                'id': 'client',
                'name': 'Cliente\nMCP',
                'icon': '📡',
                'x': 400,
                'y': 250,
                'color': Theme.INFO,
                'description': 'Se conecta al servidor MCP'
            },
            {
                'id': 'server',
                'name': 'Servidor\nMCP',
                'icon': ICONS['server'],
                'x': 550,
                'y': 250,
                'color': Theme.SECONDARY,
                'description': 'Procesa la solicitud'
            },
            {
                'id': 'modules',
                'name': 'Módulos\nEspecializados',
                'icon': ICONS['data'],
                'x': 400,
                'y': 100,
                'color': Theme.WARNING,
                'description': 'data_fetcher, ai_analyzer, etc.'
            },
            {
                'id': 'apis',
                'name': 'APIs\nExternas',
                'icon': ICONS['api'],
                'x': 550,
                'y': 100,
                'color': Theme.DANGER,
                'description': 'Yahoo Finance, OpenAI'
            },
            {
                'id': 'result',
                'name': 'Resultado',
                'icon': ICONS['result'],
                'x': 700,
                'y': 250,
                'color': Theme.SECONDARY,
                'description': 'Vuelve al usuario'
            }
        ]
        
        # Definir conexiones (flujo de datos)
        self.connections = [
            ('user', 'gui', 'Datos'),
            ('gui', 'client', 'Solicitud'),
            ('client', 'server', 'Llamada MCP'),
            ('server', 'modules', 'Procesar'),
            ('modules', 'apis', 'Obtener datos'),
            ('apis', 'modules', 'Datos'),
            ('modules', 'server', 'Resultado'),
            ('server', 'client', 'Respuesta'),
            ('client', 'gui', 'Datos'),
            ('gui', 'result', 'Mostrar')
        ]
        
        # Dibujar componentes estáticos
        self.draw_components()
        
        # Botones de control
        self.create_controls()
    
    def draw_components(self, active_components=None):
        """Dibuja los componentes en el canvas"""
        if not self.canvas:
            return
        
        self.canvas.delete("all")
        
        active = active_components or []
        
        # Dibujar conexiones
        for from_id, to_id, label in self.connections:
            from_comp = next((c for c in self.components if c['id'] == from_id), None)
            to_comp = next((c for c in self.components if c['id'] == to_id), None)
            
            if from_comp and to_comp:
                # Color de conexión
                if from_id in active and to_id in active:
                    line_color = Theme.PRIMARY
                    line_width = 3
                else:
                    line_color = Theme.BORDER
                    line_width = 1
                
                # Dibujar línea
                self.canvas.create_line(
                    from_comp['x'] + 50, from_comp['y'] + 25,
                    to_comp['x'], to_comp['y'] + 25,
                    fill=line_color,
                    width=line_width,
                    arrow=tk.LAST,
                    arrowshape=(10, 12, 3)
                )
                
                # Etiqueta de conexión
                mid_x = (from_comp['x'] + to_comp['x']) / 2
                mid_y = (from_comp['y'] + to_comp['y']) / 2
                self.canvas.create_text(
                    mid_x, mid_y - 10,
                    text=label,
                    fill=Theme.TEXT_SECONDARY,
                    font=(Theme.FONT_FAMILY, 8)
                )
        
        # Dibujar componentes
        for comp in self.components:
            is_active = comp['id'] in active
            
            # Color de fondo
            if is_active:
                bg_color = comp['color']
                outline_color = comp['color']
                outline_width = 3
            else:
                bg_color = Theme.BG_SECONDARY
                outline_color = Theme.BORDER
                outline_width = 1
            
            # Dibujar rectángulo
            self.canvas.create_rectangle(
                comp['x'], comp['y'],
                comp['x'] + 100, comp['y'] + 50,
                fill=bg_color,
                outline=outline_color,
                width=outline_width,
                tags=comp['id']
            )
            
            # Dibujar icono y texto
            text_color = Theme.TEXT_WHITE if is_active else Theme.TEXT_PRIMARY
            self.canvas.create_text(
                comp['x'] + 50, comp['y'] + 15,
                text=comp['icon'],
                font=(Theme.FONT_FAMILY, 20),
                fill=text_color
            )
            self.canvas.create_text(
                comp['x'] + 50, comp['y'] + 35,
                text=comp['name'],
                font=(Theme.FONT_FAMILY, 9, 'bold'),
                fill=text_color
            )
            
            # Tooltip al hacer hover
            self.canvas.tag_bind(
                comp['id'],
                '<Enter>',
                lambda e, desc=comp['description']: self.show_tooltip(e, desc)
            )
            self.canvas.tag_bind(comp['id'], '<Leave>', self.hide_tooltip)
    
    def show_tooltip(self, event, text):
        """Muestra tooltip"""
        # Primero ocultar cualquier tooltip anterior
        self.canvas.delete('tooltip')
        
        # Calcular posición del tooltip
        x = event.x
        y = event.y - 30
        
        # Crear un texto temporal para medir su tamaño
        temp_text = self.canvas.create_text(0, 0, text=text, font=(Theme.FONT_FAMILY, 8))
        bbox = self.canvas.bbox(temp_text)
        self.canvas.delete(temp_text)
        
        if bbox:
            padding = 8
            width = bbox[2] - bbox[0] + padding * 2
            height = bbox[3] - bbox[1] + padding * 2
            
            # Crear fondo del tooltip
            self.canvas.create_rectangle(
                x - width // 2, y - height,
                x + width // 2, y,
                fill=Theme.BG_PRIMARY,
                outline=Theme.BORDER,
                width=1,
                tags='tooltip'
            )
            
            # Crear texto del tooltip
            self.canvas.create_text(
                x, y - height // 2,
                text=text,
                fill=Theme.TEXT_PRIMARY,
                font=(Theme.FONT_FAMILY, 8),
                tags='tooltip'
            )
        else:
            # Fallback simple
            self.canvas.create_text(
                x, y,
                text=text,
                fill=Theme.TEXT_PRIMARY,
                font=(Theme.FONT_FAMILY, 8),
                tags='tooltip'
            )
    
    def hide_tooltip(self, event):
        """Oculta tooltip"""
        self.canvas.delete('tooltip')
    
    def create_controls(self):
        """Crea controles para la visualización"""
        controls_frame = ttk.Frame(self.parent)
        controls_frame.pack(pady=10)
        
        # Botón de demo
        demo_btn = ttk.Button(
            controls_frame,
            text=f"{ICONS['info']} Ver Demo del Flujo",
            command=self.run_demo
        )
        demo_btn.pack(side=tk.LEFT, padx=5)
        
        # Botón de reset
        reset_btn = ttk.Button(
            controls_frame,
            text="🔄 Reiniciar",
            command=self.reset_visualization
        )
        reset_btn.pack(side=tk.LEFT, padx=5)
        
        # Label de explicación
        explanation = ttk.Label(
            controls_frame,
            text="Haz clic en 'Ver Demo del Flujo' para ver cómo funciona MCP paso a paso",
            foreground=Theme.TEXT_SECONDARY,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_SMALL)
        )
        explanation.pack(side=tk.LEFT, padx=20)
    
    def run_demo(self):
        """Ejecuta una demostración animada del flujo"""
        if self.animation_running:
            return
        
        self.animation_running = True
        
        def animate():
            # Secuencia de pasos del flujo
            steps = [
                ['user'],
                ['user', 'gui'],
                ['user', 'gui', 'client'],
                ['user', 'gui', 'client', 'server'],
                ['user', 'gui', 'client', 'server', 'modules'],
                ['user', 'gui', 'client', 'server', 'modules', 'apis'],
                ['user', 'gui', 'client', 'server', 'modules'],
                ['user', 'gui', 'client', 'server', 'result'],
                ['user', 'gui', 'client', 'result'],
                ['user', 'gui', 'result'],
                ['user', 'result'],
                ['result']
            ]
            
            for step in steps:
                if not self.animation_running:
                    break
                self.canvas.after(0, lambda s=step: self.draw_components(s))
                time.sleep(0.8)
            
            # Mantener resultado activo un momento
            time.sleep(1)
            self.canvas.after(0, self.reset_visualization)
            self.animation_running = False
        
        threading.Thread(target=animate, daemon=True).start()
    
    def reset_visualization(self):
        """Reinicia la visualización"""
        self.animation_running = False
        self.draw_components()
    
    def highlight_flow(self, component_ids):
        """Resalta componentes específicos"""
        self.draw_components(component_ids)
