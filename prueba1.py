import numpy as np
from funciones import * 
# ==========================================
# BLOQUE PRINCIPAL: PARÁMETROS Y EJECUCIÓN
# ==========================================

# 1. Parámetros de la grilla y del ansatz inicial
N = 64			# Tamaño de la red (64 x 64)
R0 = 18.0		# Radio semilla inicial (lo ponemos un poco grande a propósito para ver cómo lo acomoda)
gamma = np.pi / 2	# 0.0 = Néel hacia afuera (minimiza la energía cuando D > 0)

# 2. Constantes físicas del Hamiltoniano (unidades adimensionales con J = 1)
J = 1.0			# Intercambio ferromagnético (fija la escala de energía)
D = 0.3			# Interacción DMI (equivalente a D/J = 0.3)
B = 0.06
K = 0.1			# Anisotropía uniaxial (equivalente a K/J = 0.1)

# 3. Creamos el estado inicial y medimos su energía antes de tocar nada
S_inicial = crear_ansatz_skyrmion(N, R0=R0, gamma=gamma)
E_ini = calcular_energia(S_inicial, J=J, D=D, B=B, K=K)
print(f"Energía inicial (ansatz): {E_ini:.6f}")

# 4. Ejecutamos el minimizador pasándole una copia para no pisar el inicial
S_relajado, E_fin, torque_fin = minimizar_tablero(S_inicial.copy(), J=J, D=D, B=B, K=K, tol=1e-10, max_barridos=20000)

# 5. Graficamos antes y después para ver qué hizo el minimizador

# 5.1. Vista 2D: se ve clarísimo cómo pasa de remolino (Bloch) a flechas radiales (Néel)
graficar_red(S_inicial, paso_flechas=2, zoom=24)
graficar_red(S_relajado, paso_flechas=1, zoom=14)

# 5.2. Vista 3D: se ve cómo se encoge la burbuja azul y se acomodan los espines en altura
graficar_red_3d(S_inicial, paso_flechas=2, zoom=24)
graficar_red_3d(S_relajado, paso_flechas=1, zoom=14)