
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

R0 = 3 #radio del sky
gamma = 0 #np.pi #helicidad. Estos no hacen nada es para la condición inicial

B_values = np.arange(0.3, 1, 0.1)

tol = 1e-8
max_barridos = 40000


# ==========================================
# 2. ANSATZ INICIAL
# ==========================================

S_inicial = crear_ansatz_skyrmion(
    N, R0=R0, gamma=gamma
)

Q1_inicial = calcular_carga_topologica(S_inicial)
Q2_inicial = calcular_carga_topologica_BL(S_inicial)

print(f"Q1 inicial (diferencias finitas): {Q1_inicial:.6f}")
print(f"Q2 inicial (Berg-Lüscher):       {Q2_inicial:.6f}")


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

    Q1 = calcular_carga_topologica(S_final)
    Q2 = calcular_carga_topologica_BL(S_final)
    R = calcular_radio_efectivo(S_final)

    convergio = torque_final < tol

    if convergio:
        categoria = clasificar_carga(Q2)
    else:
        categoria = "No convergió"

    resultados_barrido.append({
        "B": B,
        "Q1": Q1,
        "Q2": Q2,
        "Radio": R,
        "Diferencia": abs(Q1-Q2),
        "Energia": E_final,
        "Torque": torque_final,
        "Categoria": categoria,
        "Convergio": convergio
    })

    print(
    f"Q1 (dif. finitas) = {Q1:.6f} | "
    f"Q2 (Berg-Lüscher) = {Q2:.6f} | "
    f"|Q1-Q2| = {abs(Q1-Q2):.6f} | "
    f"R = {R:.4f} | "
    f"E = {E_final:.6f} | "
    f"Torque = {torque_final:.2e} | "
    f"Categoría = {categoria}"
)


# ==========================================
# 4. GRÁFICO
# ==========================================

plt.figure(figsize=(8, 5))

B_graf = [r["B"] for r in resultados_barrido]
Q1_graf = [r["Q1"] for r in resultados_barrido]
Q2_graf = [r["Q2"] for r in resultados_barrido]

plt.plot(B_graf, Q1_graf, "o-", label="Q1 (integral discreta)")
plt.plot(B_graf, Q2_graf, "s-", label="Q2 (Berg-Lüscher)")

plt.axhline(1, color="gray", linestyle="--", alpha=0.5)
plt.axhline(-1, color="gray", linestyle="--", alpha=0.5)
plt.axhline(0, color="gray", linestyle=":", alpha=0.5)

plt.xlabel("Campo magnético B")
plt.ylabel("Carga topológica Q")
plt.title("Comparación de métodos")
plt.legend()
plt.grid(alpha=0.25)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))

B_graf = [r["B"] for r in resultados_barrido]
R_graf = [r["Radio"] for r in resultados_barrido]

plt.plot(B_graf, R_graf, "o-")

plt.xlabel("Campo magnético B/J")
plt.ylabel("Radio efectivo R (a)")
plt.title("Radio efectivo frente al campo magnético")

plt.grid(alpha=0.25)
plt.tight_layout()
plt.show()

# ==========================================
# 5. GUARDAR RESULTADOS
# ==========================================

import csv

with open("barrido_campo.csv", "w", newline="") as archivo:

    escritor = csv.DictWriter(
        archivo,
        fieldnames=resultados_barrido[0].keys()
    )

    escritor.writeheader()
    escritor.writerows(resultados_barrido)

print("\nResultados guardados.")
