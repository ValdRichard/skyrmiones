
import numpy as np
import matplotlib.pyplot as plt

from funciones import *


# ==================================================
# Parámetros de la red
# ==================================================

Nx = 160
Ny = 64

# Parámetros del Hamiltoniano
J = 1.0
D = 0.3
B = 0.06
K = 0.0

# Parámetros del skyrmion inicial
R0 = 6.0
gamma = np.pi

x0 = Nx // 4
y0 = Ny // 2


# ==================================================
# Parámetros de la minimización
# ==================================================

tol = 1e-10
max_barridos = 50000


# ==================================================
# Parámetros del desplazamiento
# ==================================================

desplazamiento = 2  # sitios por iteración
n_pasos = 30


# ==================================================
# Configuración inicial
# ==================================================

S = crear_ansatz_skyrmion_rectangular(
    Nx, Ny,
    x0, y0,
    R0=R0,
    gamma=gamma
)

# Primera relajación
S, E, torque = minimizar_tablero_cinta(
    S,
    J=J, D=D, B=B, K=K,
    tol=tol,
    max_barridos=max_barridos
)


# ==================================================
# Almacenamiento de resultados
# ==================================================

configuraciones = [S.copy()]
energias = [E]

x_centro, y_centro = calcular_centro_skyrmion(S)

centros_x = [x_centro]
centros_y = [y_centro]


# ==================================================
# Desplazamiento y relajación
# ==================================================

for n in range(1, n_pasos + 1):

    print(f"\nDesplazamiento {n}/{n_pasos}")

    # Trasladamos la configuración en x
    S = np.roll(S, desplazamiento, axis=0)

    # Relajamos la nueva configuración
    S, E, torque = minimizar_tablero_cinta(
        S,
        J=J, D=D, B=B, K=K,
        tol=tol,
        max_barridos=max_barridos
    )

    # Guardamos los resultados
    configuraciones.append(S.copy())
    energias.append(E)

    x_centro, y_centro = calcular_centro_skyrmion(S)

    centros_x.append(x_centro)
    centros_y.append(y_centro)


# ==================================================
# Gráfico de la energía
# ==================================================

pasos = np.arange(n_pasos + 1)

plt.figure(figsize=(8, 5))
plt.plot(pasos, energias, "o-")
plt.xlabel("Número de desplazamientos")
plt.ylabel("Energía")
plt.title("Energía durante el desplazamiento")
plt.grid()
plt.tight_layout()
plt.show()


# ==================================================
# Gráfico de la posición del skyrmion
# ==================================================

plt.figure(figsize=(8, 5))
plt.plot(pasos, centros_x, "o-", label="Centro en x")
plt.plot(pasos, centros_y, "s-", label="Centro en y")
plt.xlabel("Número de desplazamientos")
plt.ylabel("Posición")
plt.title("Posición del skyrmion")
plt.legend()
plt.grid()
plt.tight_layout()
plt.show()


# ==================================================
# Visualización de algunas configuraciones
# ==================================================

indices = np.linspace(
    0, n_pasos, 6, dtype=int
)

fig, axes = plt.subplots(
    2, 3,
    figsize=(15, 8),
    constrained_layout=True
)

for ax, indice in zip(axes.flat, indices):

    S_plot = configuraciones[indice]

    imagen = ax.imshow(
        S_plot[:, :, 2].T,
        origin="lower",
        extent=(0, Nx, 0, Ny),
        cmap="coolwarm",
        vmin=-1,
        vmax=1,
        aspect="equal"
    )

    ax.set_title(f"Desplazamiento {indice}")
    ax.set_xlabel("x")
    ax.set_ylabel("y")

fig.colorbar(
    imagen,
    ax=axes,
    label=r"$S_z$",
    shrink=0.8
)

plt.show()
