import flet as ft
import assets.colors as c

def view_k(page: ft.Page):
    
    sensor_pH = ft.Container(
        expand=1,
        bgcolor='gray'
    )
    
    sensor_ppm = ft.Container(
        expand=1,
        bgcolor='black'
    )
    sensor_Temp = ft.Container(
        expand=1,
        bgcolor='white'
    )
    
    calibracion = ft.Row(
        [sensor_pH,sensor_ppm,sensor_Temp],
        expand=1
    )
    
    
    
    return ft.View(
        "/k",
        controls=[
            ft.Container(
                height=70,
                bgcolor=c.NAV_K,
                alignment=ft.alignment.center_left,
                padding=10,
                content=ft.Row(
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.ARROW_BACK,
                            on_click=lambda e: page.go("/")
                        ),
                        ft.Text("Calibración Sensores", color="white", size=25)
                    ]
                )
            ),
            ft.Container(
                expand=1,
                bgcolor="#111",
                content=ft.Container(
                    expand=1,
                    content=calibracion,
                )
            )
        ]
    )