
import numpy as np
import matplotlib.pyplot as plt
import csv

from SimulacionDeMuestra import *
from funcionesTopologia import *


# ==========================================
# 1. PARÁMETROS
# ==========================================

N = 64
J = 1.0

n_simulaciones = 10

b_min = 0.0
b_max = 1

d_min = 0.0
d_max = 1.0

tol = 1e-7
max_barridos =40000

rng = np.random.default_rng(42)


# ==========================================
# 2. CONFIGURACIÓN INICIAL ALEATORIA
# ==========================================

def crear_configuracion_random(N, rng):

    S = rng.normal(size=(N, N, 3))

    S /= np.linalg.norm(
        S, axis=-1, keepdims=True
    )

    return S


# ==========================================
# 3. SIMULACIONES
# ==========================================

resultados_random = []

for k in range(n_simulaciones):

    b = rng.uniform(b_min, b_max)

    d = rng.uniform(d_min, d_max)

    D = d * J

    B = b * d**2
    print(
        f"\nSimulación {k+1}/{n_simulaciones}"
        f" | b = {b:.4f}"
        f" | B = {B:.4f}"
        f" | D/J = {d:.4f}"
    )

    S_inicial = crear_configuracion_random(N, rng)

    S_final, E_final, torque_final = minimizar_tablero(
        S_inicial,
        J=J,
        D=D,
        B=B,
        tol=tol,
        max_barridos=max_barridos
    )

    Q = calcular_carga_topologica(S_final)

    convergio = torque_final < tol

    if convergio:
        categoria = clasificar_carga(Q)
    else:
        categoria = "No convergió"

    resultados_random.append({
        "B": B,
        "D/J": d,
        "J": J,
        "D": D,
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
# 4. GRÁFICO B vs D/J
# ==========================================

categorias = ["+1", "-1", "0", "Otro", "No convergió"]

plt.figure(figsize=(9, 7))

for categoria in categorias:

    puntos = [
        r for r in resultados_random
        if r["Categoria"] == categoria
    ]

    if puntos:
        plt.scatter(
            [r["B"] for r in puntos],
            [r["D/J"] for r in puntos],
            color=color_carga(categoria),
            label=categoria,
            s=45,
            alpha=0.8
        )

plt.xlabel("Campo magnético B")
plt.ylabel("D/J")
plt.title("Diagrama de parámetros: B vs D/J")

plt.legend(title="Carga topológica")
plt.grid(alpha=0.25)
plt.tight_layout()
plt.show()


# ==========================================
# 5. GRÁFICO B vs Q
# ==========================================

plt.figure(figsize=(9, 7))

for categoria in categorias:

    puntos = [
        r for r in resultados_random
        if r["Categoria"] == categoria
    ]

    if puntos:
        plt.scatter(
            [r["B"] for r in puntos],
            [r["Q"] for r in puntos],
            color=color_carga(categoria),
            label=categoria,
            s=45,
            alpha=0.8
        )

plt.xlabel("Campo magnético B")
plt.ylabel("Carga topológica Q")
plt.title("Carga topológica en función del campo")

plt.legend(title="Carga topológica")
plt.grid(alpha=0.25)
plt.tight_layout()
plt.show()


# ==========================================
# 6. GUARDAR RESULTADOS
# ==========================================

with open("diagrama_random.csv", "w", newline="") as archivo:

    escritor = csv.DictWriter(
        archivo,
        fieldnames=resultados_random[0].keys()
    )

    escritor.writeheader()
    escritor.writerows(resultados_random)

print("\nResultados guardados.")
