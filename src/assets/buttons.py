# assets/buttons.py
import flet as ft

class button_menu(ft.Container):
    def __init__(self, texto, on_click, expand,border_radius):
        super().__init__()  

        self.expand = expand
        self.alignment = ft.alignment.center
        self.on_click = on_click
        self.ink = True
        self.padding = ft.padding.symmetric(vertical=14, horizontal=5)
        self.border_radius = border_radius

        self.content = ft.Text(
            texto,
            color="#e0e6ff",
            weight=ft.FontWeight.W_600,
            size=26,
            text_align=ft.TextAlign.CENTER
        )