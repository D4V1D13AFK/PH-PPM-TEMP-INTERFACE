import flet as ft

class stats_cont(ft.Container):
    def __init__(self, texto, expand, border_radius, bgcolor=None):
        super().__init__()

        self.expand = expand
        self.border_radius = 20
        self.padding = ft.padding.symmetric(vertical=20, horizontal=10)

        # GRADIENTE (basado en tu azul original)
        self.gradient = ft.LinearGradient(
            begin=ft.alignment.top_left,
            end=ft.alignment.bottom_right,
            colors=[
                "#0b0f2a",
                "#131c60",
                "#1f2c8a",
                "#2c3fa3"
            ]
        )

        # EFECTO DE SOMBRA (depth)
        self.shadow = ft.BoxShadow(
            blur_radius=20,
            spread_radius=1,
            color="#00000088",
            offset=ft.Offset(0, 5)
        )

        # TÍTULO
        self.title = ft.Text(
            texto.upper(),
            size=16,
            weight=ft.FontWeight.W_800,
            font_family="MontserratBold",
            color="#c7d2fe",
            text_align=ft.TextAlign.CENTER
        )

        # VALOR PRINCIPAL (más protagonista)
        self.current = ft.Text(
            "0",
            size=32,
            weight=ft.FontWeight.W_800,
            font_family="MontserratBold",
            color="white",
            text_align=ft.TextAlign.CENTER
        )

        # STATS
        self.min = ft.Text(
            "MIN: 0",
            size=14,
            weight=ft.FontWeight.W_600,
            font_family="Montserrat",
            color="#d1d5db"
        )

        self.max = ft.Text(
            "MAX: 0",
            size=14,
            weight=ft.FontWeight.W_600,
            font_family="Montserrat",
            color="#d1d5db"
        )

        self.mean = ft.Text(
            "MEDIA: 0",
            size=14,
            weight=ft.FontWeight.W_600,
            font_family="Montserrat",
            color="#d1d5db"
        )

        # FILA INFERIOR
        stats_row = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_AROUND,
            controls=[self.min, self.max, self.mean]
        )

        # CONTENIDO
        self.content = ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=12,
            controls=[
                self.title,
                self.current,
                stats_row
            ]
        )

    def update_stats(self, stats):
        if stats is None:
            return

        self.current.value = f"{stats['current']:.2f}"
        self.min.value = f"MIN: {stats['min']:.2f}"
        self.max.value = f"MAX: {stats['max']:.2f}"
        self.mean.value = f"MEDIA: {stats['mean']:.2f}"

        try:
            self.update()
        except:
            pass