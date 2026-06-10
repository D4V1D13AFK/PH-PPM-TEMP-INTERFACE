import matplotlib.pyplot as plt
import matplotlib.animation as animation
import time
import threading


def start_plot(stats_manager):
    # correr matplotlib en hilo separado
    thread = threading.Thread(target=_run_plot, args=(stats_manager,), daemon=True)
    thread.start()


def _run_plot(stats_manager):

    tiempo_inicial = time.time()

    tiempos = []
    datos_ph = []
    datos_ppm = []
    datos_temp = []

    fig, ax = plt.subplots()

    fig.patch.set_facecolor('#0a0f14')
    ax.set_facecolor('#0f2a2e')

    linea_ph, = ax.plot([], [], lw=2.5, color='#ff6b6b', label='pH')
    linea_ppm, = ax.plot([], [], lw=2.5, color='#2ec4b6', label='PPM')
    linea_temp, = ax.plot([], [], lw=2.5, color='#fbbf24', label='Temp')

    ax.set_ylim(0, 1500)
    ax.tick_params(colors='white')

    ax.set_xlabel('Tiempo (s)', color='white')
    ax.set_ylabel('Valores', color='white')
    ax.set_title('Sensores en tiempo real', color='white', fontweight='bold')

    ax.grid(color='#90dbf4', linestyle='--', alpha=0.2)

    legend = ax.legend()
    for text in legend.get_texts():
        text.set_color("white")

    info = ax.text(
        0.02, 0.95, '',
        transform=ax.transAxes,
        color='white',
        fontsize=10,
        verticalalignment='top'
    )

    def update(frame):
        stats_ph = stats_manager.get_stats("PH")
        stats_ppm = stats_manager.get_stats("PPM")
        stats_temp = stats_manager.get_stats("TEMP")

        if not stats_ph or not stats_ppm or not stats_temp:
            return linea_ph, linea_ppm, linea_temp

        t = time.time() - tiempo_inicial

        tiempos.append(t)
        datos_ph.append(stats_ph["current"])
        datos_ppm.append(stats_ppm["current"])
        datos_temp.append(stats_temp["current"])

        ax.set_xlim(max(0, t - 10), t)

        linea_ph.set_data(tiempos, datos_ph)
        linea_ppm.set_data(tiempos, datos_ppm)
        linea_temp.set_data(tiempos, datos_temp)

        info.set_text(
            f'pH: {stats_ph["current"]:.2f}\n'
            f'PPM: {stats_ppm["current"]:.2f}\n'
            f'Temp: {stats_temp["current"]:.2f}'
        )

        return linea_ph, linea_ppm, linea_temp

    # GUARDAR REFERENCIA (CRÍTICO)
    ani = animation.FuncAnimation(
        fig,
        update,
        interval=100,
        cache_frame_data=False
    )

    plt.show()