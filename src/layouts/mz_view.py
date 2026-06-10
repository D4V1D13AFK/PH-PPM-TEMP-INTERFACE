import flet as ft
import assets.colors as c

def view_mz(page: ft.Page):
    return ft.View(
        "/mz",
        controls=[
            ft.Container(
                height=70,
                bgcolor=c.NAV_MZ,
                alignment=ft.alignment.center_left,
                padding=10,
                content=ft.Row(
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.ARROW_BACK,
                            on_click=lambda e: page.go("/")
                        ),
                        ft.Text("Pendiente", color="white", size=25)
                    ]
                )
            ),
            ft.Container(
                expand=1,
                bgcolor="#111",
                content=ft.Text("Contenido Mz", color="white")
            )
        ]
    )