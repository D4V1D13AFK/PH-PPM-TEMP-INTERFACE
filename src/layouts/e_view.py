import flet as ft
import assets.colors as c

def view_e(page: ft.Page):
    return ft.View(
        "/e",
        controls=[
            ft.Container(
                height=70,
                bgcolor=c.NAV_E,
                alignment=ft.alignment.center_left,
                padding=10,
                content=ft.Row(
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.ARROW_BACK,
                            on_click=lambda e: page.go("/")
                        ),
                        ft.Text("Potable?", color="white", size=25)
                    ]
                )
            ),
            ft.Container(
                expand=1,
                bgcolor="#111",
                content=ft.Text("Contenido E", color="white")
            )
        ]
    )