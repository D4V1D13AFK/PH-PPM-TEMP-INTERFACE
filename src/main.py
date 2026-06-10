import flet as ft
import asyncio
from assets.buttons import button_menu
import assets.colors as c

from layouts.k_view import view_k
from layouts.m_view import view_m
from layouts.e_view import view_e
from layouts.mz_view import view_mz

from functions.serial_reader import SerialReader
from functions.stats_manager import StatsManager


def main(page: ft.Page):
    page.title = 'Practica Lab'

    page.fonts = {
        "Montserrat": "src/assets/fonts/static/Montserrat-Regular.ttf",
        "MontserratBold": "src/assets/fonts/static/Montserrat-Bold.ttf",
    }

    page.theme = ft.Theme(font_family="Montserrat")

    page.reader = SerialReader()
    page.stats_manager = StatsManager()
    page.serial_task_running = False

    async def global_serial_task():
        while True:
            if page.reader.ser:
                data = page.reader.read_data()
                if data:
                    page.stats_manager.update(data)
            await asyncio.sleep(0.5)

    if not page.serial_task_running:
        page.serial_task_running = True
        page.run_task(global_serial_task)

    def route_change(route):
        page.views.clear()

        if page.route == "/":
            page.views.append(menu_view())
        elif page.route == "/k":
            page.views.append(view_k(page))
        elif page.route == "/m":
            page.views.append(view_m(page))
        elif page.route == "/e":
            page.views.append(view_e(page))
        elif page.route == "/mz":
            page.views.append(view_mz(page))

        page.update()

    page.on_route_change = route_change

    def go(route):
        page.go(route)

    def menu_view():

        titulo = ft.Container(
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=0,
                controls=[
                    ft.Text(
                        "PRACTICA LAB",
                        size=38,
                        weight=ft.FontWeight.W_800,
                        font_family="MontserratBold",
                        color="white"
                    ),
                    ft.Text(
                        "Ciencias Básicas",
                        size=14,
                        font_family="Montserrat",
                        color="#cbd5f5"
                    )
                ]
            )
        )

        def click_k(e): go("/k")
        def click_m(e): go("/m")
        def click_e(e): go("/e")
        def click_mz(e): go("/mz")

        def styled_button(text, click, colors):
            btn = button_menu(text, click, expand=1, border_radius=18)
            btn.gradient = ft.LinearGradient(colors=colors)
            btn.shadow = ft.BoxShadow(
                blur_radius=20,
                spread_radius=1,
                color="#00000088",
                offset=ft.Offset(0, 6)
            )
            return btn

        button_k = styled_button("Calibración Sensores", click_k, c.BUTTON_K)
        button_m = styled_button("Graficación Tiempo Real", click_m, c.BUTTON_M)
        button_e = styled_button("¿Agua Potable?", click_e, c.BUTTON_E)
        button_mz = styled_button("Pendiente", click_mz, c.BUTTON_MZ)

        menu = ft.Column(
            expand=1,
            spacing=20,
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[button_k, button_m, button_e, button_mz]
        )

        image_1 = ft.Container(
            expand=1,
            border_radius=20,
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            content=ft.Image(
                src="src\\assets\\depretirita.png",
                fit=ft.ImageFit.COVER,
                expand=True
            )
        )

        main_1 = ft.Row(
            expand=1,
            spacing=20,
            controls=[menu, image_1]
        )

        Navbar = ft.Container(
            height=90,
            alignment=ft.alignment.center,
            padding=10,
            gradient=ft.LinearGradient(
                begin=ft.alignment.center_left,
                end=ft.alignment.center_right,
                colors=[
                    "#0f0c1a",
                    "#1f1233",
                    "#2E1C4B",
                    "#4a3a6a",
                    "#665086"
                ]
            ),
            shadow=ft.BoxShadow(
                blur_radius=25,
                spread_radius=1,
                color="#000000aa",
                offset=ft.Offset(0, 4)
            ),
            content=titulo
        )

        footer = ft.Container(
            alignment=ft.alignment.center,
            padding=10,
            content=ft.Text(
                "© 2026 All rights reserved - David González Arenas",
                size=12,
                color="#94a3b8",
                font_family="Montserrat"
            )
        )

        Main = ft.Column(
            expand=1,
            controls=[
                ft.Container(
                    expand=1,
                    padding=25,
                    content=main_1,
                    gradient=ft.LinearGradient(
                        begin=ft.alignment.top_left,
                        end=ft.alignment.bottom_right,
                        colors=[
                            "#020617",
                            "#050a1f",
                            "#0a0f2a",
                            "#0f172a"
                        ]
                    )
                ),
                footer
            ]
        )

        return ft.View("/", controls=[Navbar, Main])

    page.go("/")


ft.app(target=main)