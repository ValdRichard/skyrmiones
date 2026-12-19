
import numpy as np
import matplotlib.pyplot as plt

from SimulacionDeMuestra import * 
from funcionesTopologia import *


# ==========================================
# 1. PARÁMETROS
# ==========================================

N = 64
J = 1.0
D = 1.0

R0 = 18  #radio del sky
gamma = np.pi/2 #helicidad. Estos no hacen nada es para la condición inicial

B_values = np.arange(0.0, 0.1, 0.1)

tol = 1e-8
max_barridos = 40000


# ==========================================
# 2. ANSATZ INICIAL
# ==========================================

S_inicial = crear_ansatz_skyrmion(
    N, R0=R0, gamma=gamma
)

print(
    "Carga topológica inicial:",
    calcular_carga_topologica(S_inicial)
)


# ==========================================
# 3. BARRIDO DEL CAMPO
# ==========================================

resultados_barrido = []

for B in B_values:

    print(f"\nSimulando B = {B:.4f}")

    S_final, E_final, torque_final = minimizar_tablero(
        S_inicial.copy(),
        J=J,
        D=D,
        B=B,
        tol=tol,
        max_barridos=max_barridos
    )

    Q = calcular_carga_topologica(S_final)
    R = calcular_radio_efectivo(S_final)

    convergio = torque_final < tol

    if convergio:
        categoria = clasificar_carga(Q)
    else:
        categoria = "No convergió"

    resultados_barrido.append({
        "B": B,
        "Q": Q,
        "Energia": E_final,
        "Torque": torque_final,
        "Categoria": categoria,
        "Convergio": convergio
    })

    print(
        f"Q = {Q:.5f} | "
        f"E = {E_final:.6f} | "
        f"Torque = {torque_final:.2e} | "
        f"Categoría = {categoria}"
    )


# ==========================================
# 4. GRÁFICO
# ==========================================

plt.figure(figsize=(10, 3.5))

categorias = ["+1", "-1", "0", "Otro", "No convergió"]

for categoria in categorias:

    puntos = [
        r for r in resultados_barrido
        if r["Categoria"] == categoria
    ]

    if puntos:
        plt.scatter(
            [r["B"] for r in puntos],
            np.zeros(len(puntos)),
            color=color_carga(categoria),
            label=categoria,
            s=65
        )

plt.xlabel("Campo magnético B")
plt.yticks([])
plt.ylim(-0.5, 0.5)

plt.title("Configuraciones finales para D/J = 1")

plt.legend(title="Carga topológica")
plt.grid(axis="x", alpha=0.25)
plt.tight_layout()
plt.show()


# ==========================================
# 5. GUARDAR RESULTADOS
# ==========================================

import csv

with open(
    r"Datos",
    "w",
    newline=""
) as archivo:

    escritor = csv.DictWriter(
        archivo,
        fieldnames=resultados_barrido[0].keys()
    )

    escritor.writeheader()
    escritor.writerows(resultados_barrido)

print("\nResultados guardados.")
