import flet as ft
import asyncio
from assets.stats import stats_cont


def view_m(page: ft.Page):

    reader = page.reader
    stats_manager = page.stats_manager

    # bandera para evitar crash al salir de la vista
    view_active = {"status": True}

    # ========================
    # CONTENEDORES SENSORES
    # ========================
    sensor_pH = stats_cont('Sensor pH', expand=1, border_radius=20)
    sensor_ppm = stats_cont('Sensor ppm', expand=1, border_radius=20)
    sensor_temp = stats_cont('Sensor Temp', expand=1, border_radius=20)

    # ========================
    # BOTÓN GRAFICAR
    # ========================
    def ir_grafica(e):
        from functions.real_time_plot import start_plot
        start_plot(stats_manager)

    boton_grafica = ft.Container(
        expand=1,
        border_radius=20,
        alignment=ft.alignment.center,
        ink=True,
        on_click=ir_grafica,
        gradient=ft.LinearGradient(
            begin=ft.alignment.top_left,
            end=ft.alignment.bottom_right,
            colors=[
                "#140f2d",
                "#2E1C4B",
                "#4a3a6a",
                "#665086"
            ]
        ),
        shadow=ft.BoxShadow(
            blur_radius=25,
            spread_radius=1,
            color="#00000099",
            offset=ft.Offset(0, 6)
        ),
        content=ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(ft.Icons.SHOW_CHART, size=45, color="#e0e7ff"),
                ft.Text(
                    "GRAFICAR",
                    size=22,
                    weight=ft.FontWeight.W_800,
                    font_family="MontserratBold",
                    color="white"
                )
            ]
        )
    )

    # ========================
    # GRID PRINCIPAL
    # ========================
    stats = ft.Column(
        controls=[
            ft.Row([sensor_pH, sensor_ppm], expand=1, spacing=20),
            ft.Row([sensor_temp, boton_grafica], expand=1, spacing=20),
        ],
        expand=1,
        spacing=20
    )

    # ========================
    # CONEXIÓN SERIAL
    # ========================
    input_com = ft.TextField(
        label="Puerto COM",
        width=200,
        border_radius=10
    )

    estado = ft.Text(
        "Desconectado",
        color="red",
        weight=ft.FontWeight.W_700,
        size=16,
        font_family="MontserratBold"
    )

    conectado = {"status": False}

    def conectar(e):
        port = input_com.value

        if reader.connect(port):
            estado.value = f"Conectado a {port}"
            estado.color = "green"
            conectado["status"] = True
        else:
            estado.value = "Error al conectar"
            estado.color = "red"

        page.update()

    boton_conectar = ft.ElevatedButton(
        "Conectar",
        on_click=conectar,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=10),
        )
    )

    barra_conexion = ft.Row(
        controls=[input_com, boton_conectar, estado],
        spacing=15
    )

    # ========================
    # LOOP UI (SEGURO)
    # ========================
    async def update_ui():
        while view_active["status"]:
            if reader.ser and reader.ser.is_open:
                try:
                    sensor_pH.update_stats(stats_manager.get_stats("PH"))
                    sensor_ppm.update_stats(stats_manager.get_stats("PPM"))
                    sensor_temp.update_stats(stats_manager.get_stats("TEMP"))
                except:
                    pass
            await asyncio.sleep(0.5)

    page.run_task(update_ui)

    # detectar salida de la vista
    def on_view_pop(e):
        view_active["status"] = False

    page.on_view_pop = on_view_pop

    # ========================
    # VISTA COMPLETA
    # ========================
    return ft.View(
        "/m",
        controls=[

            # NAVBAR (tu estilo respetado)
            ft.Container(
                height=70,
                padding=15,
                gradient=ft.LinearGradient(
                    begin=ft.alignment.center_left,
                    end=ft.alignment.center_right,
                    colors=[
                        "#1f1233",
                        "#2E1C4B",
                        "#4a3a6a",
                        "#665086",
                        "#7a5f9e"
                    ]
                ),
                content=ft.Row(
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.ARROW_BACK,
                            on_click=lambda e: page.go("/")
                        ),
                        ft.Text(
                            "GRAFICACIÓN TIEMPO REAL",
                            size=26,
                            weight=ft.FontWeight.W_800,
                            font_family="MontserratBold",
                            color="white"
                        )
                    ]
                )
            ),

            # SECCIÓN CONEXIÓN
            ft.Container(
                padding=15,
                bgcolor="#1a1a2e",
                content=barra_conexion
            ),

            # ÁREA PRINCIPAL (FONDO CON GRADIENTE)
            ft.Container(
                expand=1,
                padding=20,
                content=stats,
                gradient=ft.LinearGradient(
                    begin=ft.alignment.top_left,
                    end=ft.alignment.bottom_right,
                    colors=[
                        "#020617",
                        "#050a1f",
                        "#0a0f2a"
                    ]
                )
            )
        ]
    )