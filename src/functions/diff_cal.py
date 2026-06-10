import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import r2_score

# Leer CSV
df = pd.read_csv('src/functions/datos_simulados_agua.csv')

# Datos
pH = df['pH']
temperatura = df['temperatura_C']
ppm = df['PPM']

# Eje X
x = np.arange(len(df))

# Crear figura
fig, axs = plt.subplots(3, 1, figsize=(10, 12))


coef_ph = np.polyfit(x, pH, 2) 
func_ph = np.poly1d(coef_ph)

y_ph = func_ph(x)

r2_ph = r2_score(pH, y_ph)

axs[0].scatter(x, pH, label='Datos')
axs[0].plot(x, y_ph, label='Ajuste')

axs[0].set_title(f'pH | R² = {r2_ph:.4f}')
axs[0].set_xlabel('Muestra')
axs[0].set_ylabel('pH')

# Mostrar función en gráfica
axs[0].text(
    0.02,
    0.95,
    str(func_ph),
    transform=axs[0].transAxes,
    fontsize=8,
    verticalalignment='top',
    bbox=dict(boxstyle='round', facecolor='white')
)

axs[0].legend()


coef_temp = np.polyfit(x, temperatura, 1)
func_temp = np.poly1d(coef_temp)

y_temp = func_temp(x)

r2_temp = r2_score(temperatura, y_temp)

axs[1].scatter(x, temperatura, label='Datos')
axs[1].plot(x, y_temp, label='Ajuste')

axs[1].set_title(f'Temperatura | R² = {r2_temp:.4f}')
axs[1].set_xlabel('Muestra')
axs[1].set_ylabel('°C')

axs[1].text(
    0.02,
    0.95,
    str(func_temp),
    transform=axs[1].transAxes,
    fontsize=8,
    verticalalignment='top',
    bbox=dict(boxstyle='round', facecolor='white')
)

axs[1].legend()



coef_ppm = np.polyfit(x, ppm, 4)
func_ppm = np.poly1d(coef_ppm)

y_ppm = func_ppm(x)

r2_ppm = r2_score(ppm, y_ppm)

axs[2].scatter(x, ppm, label='Datos')
axs[2].plot(x, y_ppm, label='Ajuste')

axs[2].set_title(f'PPM | R² = {r2_ppm:.4f}')
axs[2].set_xlabel('Muestra')
axs[2].set_ylabel('PPM')

axs[2].text(
    0.02,
    0.95,
    str(func_ppm),
    transform=axs[2].transAxes,
    fontsize=8,
    verticalalignment='top',
    bbox=dict(boxstyle='round', facecolor='white')
)

axs[2].legend()

# Ajustar espacios
plt.tight_layout()

# Mostra
plt.show()