
import matplotlib.pyplot as plt
import numpy as np

def graficar_red(S, paso_flechas=1, zoom=16):
	N = S.shape[0]
	if zoom is not None:
		c = N // 2
		S_plot = S[c - zoom : c + zoom, c - zoom : c + zoom]
		coords = np.arange(c - zoom, c + zoom, paso_flechas)
		extent = [c - zoom - 0.5, c + zoom - 0.5, c - zoom - 0.5, c + zoom - 0.5]
	else:
		S_plot = S
		coords = np.arange(0, N, paso_flechas)
		extent = [-0.5, N - 0.5, -0.5, N - 0.5]

	fig, ax = plt.subplots(figsize=(6.5, 5.5))
	im = ax.imshow(S_plot[:, :, 2].T, origin="lower", cmap="coolwarm", vmin=-1.0, vmax=1.0, extent=extent)
	plt.colorbar(im, ax=ax, label=r"$S_z$")

	X, Y = np.meshgrid(coords, coords, indexing="ij")
	U = S_plot[::paso_flechas, ::paso_flechas, 0]
	V = S_plot[::paso_flechas, ::paso_flechas, 1]

	ax.quiver(X, Y, U, V, color="black", pivot="mid", width=0.0045, headwidth=4, headlength=4.5)
	ax.set_xlabel("x (a)")
	ax.set_ylabel("y (a)")
	ax.set_title("Vista superior 2D (color: $S_z$, flechas: $S_x, S_y$)")
	plt.tight_layout()
	plt.show()
	
def graficar_red_3d_flaco(S, paso_flechas=1, zoom=12):
    N = S.shape[0]

    # Recorte alrededor del centro
    if zoom is not None:
        c = N // 2
        S_plot = S[c - zoom : c + zoom, c - zoom : c + zoom]
        coords = np.arange(c - zoom, c + zoom, paso_flechas)
    else:
        S_plot = S
        coords = np.arange(0, N, paso_flechas)

    X, Y = np.meshgrid(coords, coords, indexing="ij")
    Z = np.zeros_like(X, dtype=np.float64)

    U = S_plot[::paso_flechas, ::paso_flechas, 0]
    V = S_plot[::paso_flechas, ::paso_flechas, 1]
    W = S_plot[::paso_flechas, ::paso_flechas, 2]

    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection="3d")

    # Plano de la red
    plano_x = np.array([
        [coords[0], coords[-1]],
        [coords[0], coords[-1]]
    ])

    plano_y = np.array([
        [coords[0], coords[0]],
        [coords[-1], coords[-1]]
    ])

    ax.plot_surface(
        plano_x,
        plano_y,
        np.zeros((2, 2)),
        color="lightgray",
        alpha=0.25
    )

    # Colores según Sz
    cmap = plt.cm.coolwarm
    norm = plt.Normalize(vmin=-1.0, vmax=1.0)

    rgba = cmap(norm(W.ravel()))
    colores_quiver = np.vstack([
        rgba,
        np.repeat(rgba, 2, axis=0)
    ])

    # Flechas 3D
    longitud_flecha = 0.8 * paso_flechas

    ax.quiver(
        X, Y, Z,
        U, V, W,
        length=longitud_flecha,
        normalize=True,
        colors=colores_quiver,
        linewidth=1.2,
    )

    # Barra de color
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
    sm.set_array([])

    plt.colorbar(
        sm,
        ax=ax,
        shrink=0.6,
        pad=0.1,
        label=r"$S_z$"
    )

    ax.set_xlim(coords[0] - 1, coords[-1] + 1)
    ax.set_ylim(coords[0] - 1, coords[-1] + 1)
    ax.set_zlim(-1.2 * longitud_flecha, 1.2 * longitud_flecha)

    ax.set_box_aspect([1, 1, 0.35])

    ax.set_xlabel("x (a)")
    ax.set_ylabel("y (a)")
    ax.set_zlabel(r"$S_z$")
    ax.set_title("Espines 3D sobre la red")

    plt.tight_layout()
    plt.show()


def graficar_red_3d(S, paso_flechas=1, zoom=12):
	N = S.shape[0]
	if zoom is not None:
		c = N // 2
		S_plot = S[c - zoom : c + zoom, c - zoom : c + zoom]
		coords = np.arange(c - zoom, c + zoom, paso_flechas)
	else:
		S_plot = S
		coords = np.arange(0, N, paso_flechas)

	X, Y = np.meshgrid(coords, coords, indexing="ij")
	Z = np.zeros_like(X, dtype=np.float64)

	U = S_plot[::paso_flechas, ::paso_flechas, 0]
	V = S_plot[::paso_flechas, ::paso_flechas, 1]
	W = S_plot[::paso_flechas, ::paso_flechas, 2]

	fig = plt.figure(figsize=(9, 7))
	ax = fig.add_subplot(111, projection="3d")

	# Plano más transparente para no velar las flechas azules que apuntan debajo de z = 0
	plano_x = np.array([[coords[0], coords[-1]], [coords[0], coords[-1]]])
	plano_y = np.array([[coords[0], coords[0]], [coords[-1], coords[-1]]])
	ax.plot_surface(plano_x, plano_y, np.zeros((2, 2)), color="lightgray", alpha=0.15)

	# Alinea el color del cuerpo y de las dos aletas de cada cabeza con su S_z
	cmap = plt.cm.coolwarm
	norm = plt.Normalize(vmin=-1.0, vmax=1.0)
	rgba = cmap(norm(W.ravel()))
	colores_quiver = np.tile(rgba, (3, 1))

	# linewidth engrosa la flecha y arrow_length_ratio agranda la cabeza (por defecto es 0.3)
	longitud_flecha = 0.95 * paso_flechas
	ax.quiver(X, Y, Z, U, V, W, length=longitud_flecha, normalize=True, arrow_length_ratio=0.45, colors=colores_quiver, linewidth=2.3)

	sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
	sm.set_array([])
	plt.colorbar(sm, ax=ax, shrink=0.6, pad=0.1, label=r"$S_z$")

	ax.set_xlim(coords[0] - 1, coords[-1] + 1)
	ax.set_ylim(coords[0] - 1, coords[-1] + 1)
	ax.set_zlim(-1.2 * longitud_flecha, 1.2 * longitud_flecha)
	ax.set_box_aspect([1, 1, 0.45])
	ax.set_xlabel("x (a)")
	ax.set_ylabel("y (a)")
	ax.set_zlabel(r"$S_z$")
	plt.tight_layout()
	plt.show()

# Definimos la función del ansatz inicial.
# N: tamaño de la grilla cuadrada (N x N sitios, con constante de red a = 1).
# R0=6.0: radio semilla inicial (en unidades de a). Se elige chico frente a N/2 (ej. 6 << 32)
#         para que en los bordes de la caja el espín ya valga +z y no haya efectos de borde.
# gamma=np.pi: ángulo de helicidad. Vale pi por defecto porque corresponde a un skyrmion
#              de Néel con flechas radiales hacia adentro, que es el que minimiza la DMI interfacial con D > 0.
def crear_ansatz_skyrmion(N, R0=6.0, gamma=np.pi):
	# Generamos los índices enteros [0, 1, ..., N-1] y corremos el origen al centro (N/2, N/2).
	# Decisión: usar N / 2.0 (y no (N-1)/2.0) hace que el centro caiga exactamente sobre el nodo
	# entero (32, 32) si N=64, garantizando que exista un sitio central con rho = 0 y S_z = -1 exacto.
	x = np.arange(N) - N / 2.0
	y = np.arange(N) - N / 2.0

	# Construimos las grillas 2D de coordenadas relativas respecto del centro.
	# Decisión: indexing="ij" fuerza la convención matricial donde el primer índice (eje 0)
	# corresponde a X y el segundo (eje 1) a Y (por defecto NumPy usa "xy", que los invierte).
	X, Y = np.meshgrid(x, y, indexing="ij")

	# Distancia radial rho = sqrt(X^2 + Y^2) de cada nodo al centro del skyrmion (en unidades de a).
	# Decisión: np.hypot es numéricamente más seguro contra overflow y más limpio que elevar al cuadrado.
	rho = np.hypot(X, Y)

	# Ángulo polar phi en [-pi, pi] que indica en qué dirección cardinal está cada nodo respecto del centro.
	# Decisión: usamos arctan2(Y, X) (primero Y, luego X) en vez de arctan(Y/X) para resolver
	# automáticamente los 4 cuadrantes y evitar divisiones por cero cuando X = 0.
	phi = np.arctan2(Y, X)

	# Perfil polar theta(rho): controla cuánto se inclina el espín respecto del eje +z.
	# Decisión: la exponencial cumple exactamente las dos condiciones topológicas de borde:
	# en el centro (rho = 0) vale pi (S_z = -1) y lejos (rho >> R0) tiende a 0 (S_z = +1).
	theta = np.pi * np.exp(-rho / R0)

	# Ángulo azimutal psi: fija hacia dónde apunta la proyección del espín en el plano xy,
	# atando la orientación de la flecha (psi) con la posición angular en la grilla (phi).
	psi = phi + gamma

	# Reservamos memoria para la grilla 3D de forma (N, N, 3).
	# Decisión: np.empty evita escribir ceros innecesarios porque vamos a llenar las 3 capas ya mismo;
	# dtype=np.float64 (doble precisión) es imprescindible para que luego el torque residual
	# converja debajo de 10^-10 sin chocar con el ruido de punto flotante.
	S = np.empty((N, N, 3), dtype=np.float64)

	# Pasamos de coordenadas esféricas (theta, psi) a componentes cartesianas (Sx, Sy, Sz) en cada sitio.
	S[:, :, 0] = np.sin(theta) * np.cos(psi)
	S[:, :, 1] = np.sin(theta) * np.sin(psi)
	S[:, :, 2] = np.cos(theta)

	# Normalización explícita para blindar la ligadura física |S_i| = 1.
	# Decisión: axis=-1 calcula la norma euclidiana sobre las 3 componentes de cada sitio, y
	# keepdims=True mantiene la forma (N, N, 1) para que NumPy divida cada vector por su módulo.
	S /= np.linalg.norm(S, axis=-1, keepdims=True)

	# Devolvemos la configuración inicial lista para graficar o pasar al minimizador.
	return S

def calcular_energia(S, J=1.0, D=0.3, B=0.06):
    # Vecinos hacia adelante con condiciones de contorno periódicas
    S_der = np.roll(S, shift=-1, axis=0)	# (i + 1, j)
    S_arr = np.roll(S, shift=-1, axis=1)	# (i, j + 1)

    # 1. Intercambio: -J * (S_i . S_der + S_i . S_arr)
    E_ex = -J * np.sum(S * (S_der + S_arr))

    # 2. DMI interfacial (Néel):
    # Enlace +x: D_x = +D y_hat -> D * (S_z * S_der_x - S_x * S_der_z)
    # Enlace +y: D_y = -D x_hat -> -D * (S_y * S_arr_z - S_z * S_arr_y)
    dmi_x = D * (S[:, :, 2] * S_der[:, :, 0] - S[:, :, 0] * S_der[:, :, 2])
    dmi_y = -D * (S[:, :, 1] * S_arr[:, :, 2] - S[:, :, 2] * S_arr[:, :, 1])
    E_dmi = np.sum(dmi_x + dmi_y)

    # 3. Zeeman: -B * sum(S_z)
    E_z = -B * np.sum(S[:, :, 2])


    return E_ex + E_dmi + E_z

def calcular_campo_efectivo(S, J=1.0, D=0.3, B=0.06):
	S_der = np.roll(S, shift=-1, axis=0)	# (i + 1, j)
	S_izq = np.roll(S, shift=1, axis=0)		# (i - 1, j)
	S_arr = np.roll(S, shift=-1, axis=1)	# (i, j + 1)
	S_aba = np.roll(S, shift=1, axis=1)		# (i, j - 1)

	# 1. Intercambio: -J * suma de los 4 vecinos
	h_ex = -J * (S_der + S_izq + S_arr + S_aba)

	# 2. DMI interfacial: D * [(S_der - S_izq) x y_hat - (S_arr - S_aba) x x_hat]
	# Usando v x y_hat = (-v_z, 0, v_x)  y  v x x_hat = (0, v_z, -v_y)
	diff_x = S_der - S_izq
	diff_y = S_arr - S_aba

	h_dmi = np.zeros_like(S)
	h_dmi[:, :, 0] = D * (-diff_x[:, :, 2])
	h_dmi[:, :, 1] = -D * (diff_y[:, :, 2])
	h_dmi[:, :, 2] = D * (diff_x[:, :, 0] + diff_y[:, :, 1])

	# 3. Zeeman: (0, 0, -B)
	h_z = np.zeros_like(S)
	h_z[:, :, 2] = -B

	return h_ex + h_dmi + h_z

def calcular_torque_max(S, h):
	torque = np.cross(S, h)
	normas_torque = np.linalg.norm(torque, axis=-1)
	return np.max(normas_torque)

def minimizar_tablero(S, J=1.0, D=0.3, B=0.06, tol=1e-10, max_barridos=50000):
	N = S.shape[0]
	idx = np.arange(N)
	I, J_idx = np.meshgrid(idx, idx, indexing="ij")
	mascara_par = (I + J_idx) % 2 == 0
	mascara_impar = ~mascara_par

	E_anterior = calcular_energia(S, J=J, D=D, B=B)

	for barrido in range(1, max_barridos + 1):
		# Medio barrido 1: actualizamos casillas pares (vecinos impares fijos)
		h = calcular_campo_efectivo(S, J=J, D=D, B=B)
		norm_h_par = np.linalg.norm(h[mascara_par], axis=-1, keepdims=True)
		norm_h_par = np.where(norm_h_par == 0.0, 1.0, norm_h_par)
		S[mascara_par] = -h[mascara_par] / norm_h_par

		# Medio barrido 2: recalculamos h y actualizamos casillas impares (vecinos pares ya actualizados)
		h = calcular_campo_efectivo(S, J=J, D=D, B=B)
		norm_h_impar = np.linalg.norm(h[mascara_impar], axis=-1, keepdims=True)
		norm_h_impar = np.where(norm_h_impar == 0.0, 1.0, norm_h_impar)
		S[mascara_impar] = -h[mascara_impar] / norm_h_impar

		# Renormalización periódica para evitar deriva numérica
		S /= np.linalg.norm(S, axis=-1, keepdims=True)

		# Diagnóstico de energía y torque residual cada 100 barridos
		if barrido % 100 == 0 or barrido == 1:
			h = calcular_campo_efectivo(S, J=J, D=D, B=B)
			torque_max = calcular_torque_max(S, h)
			E_actual = calcular_energia(S, J=J, D=D, B=B)

			if E_actual > E_anterior + 1e-12:
				print(f"Advertencia en barrido {barrido}: la energía subió ({E_anterior:.8f} -> {E_actual:.8f})")
			E_anterior = E_actual

			if torque_max < tol:
				print(f"Convergencia en barrido {barrido} | E = {E_actual:.8f} | torque_max = {torque_max:.2e}")
				return S, E_actual, torque_max

	h = calcular_campo_efectivo(S, J=J, D=D, B=B)
	torque_max = calcular_torque_max(S, h)
	E_actual = calcular_energia(S, J=J, D=D, B=B)
	print(f"Máximo de barridos ({max_barridos}) | E = {E_actual:.8f} | torque_max = {torque_max:.2e}")
	return S, E_actual, torque_max

#RED TIPO CINTA

def crear_ansatz_skyrmion_rectangular(
    Nx, Ny, x0, y0, R0=6.0, gamma=np.pi
):
    """
    Crea un skyrmion en una red rectangular Nx x Ny,
    con centro en (x0,y0).
    """

    x = np.arange(Nx)
    y = np.arange(Ny)

    X, Y = np.meshgrid(x - x0, y - y0, indexing="ij")

    rho = np.hypot(X, Y)
    phi = np.arctan2(Y, X)

    theta = np.pi * np.exp(-rho/R0)
    psi = phi + gamma

    S = np.empty((Nx, Ny, 3), dtype=np.float64)

    S[:, :, 0] = np.sin(theta)*np.cos(psi)
    S[:, :, 1] = np.sin(theta)*np.sin(psi)
    S[:, :, 2] = np.cos(theta)

    S /= np.linalg.norm(S, axis=-1, keepdims=True)

    return S


def calcular_campo_efectivo_cinta(S, J=1.0, D=0.3, B=0.06, K=0.0):

    # Vecinos en x: condiciones periódicas
    S_xp = np.roll(S, -1, axis=0)
    S_xm = np.roll(S,  1, axis=0)

    # Vecinos en y: bordes abiertos
    S_yp = np.zeros_like(S)
    S_ym = np.zeros_like(S)

    S_yp[:, :-1, :] = S[:, 1:, :]
    S_ym[:, 1:, :] = S[:, :-1, :]

    # Intercambio
    h_ex = -J * (S_xp + S_xm + S_yp + S_ym)

    # Diferencias entre vecinos
    diff_x = S_xp - S_xm
    diff_y = S_yp - S_ym

    # DMI
    h_dmi = np.zeros_like(S)

    h_dmi[:, :, 0] = -D * diff_x[:, :, 2]
    h_dmi[:, :, 1] = -D * diff_y[:, :, 2]
    h_dmi[:, :, 2] = D * (
        diff_x[:, :, 0] + diff_y[:, :, 1]
    )

    # Zeeman
    h_z = np.zeros_like(S)
    h_z[:, :, 2] = -B

    # Anisotropía
    h_k = np.zeros_like(S)
    h_k[:, :, 2] = -2 * K * S[:, :, 2]

    return h_ex + h_dmi + h_z + h_k


def calcular_energia_cinta(S, J=1.0, D=0.3, B=0.06, K=0.0):

    # Vecinos en x: condiciones periódicas
    S_x = np.roll(S, -1, axis=0)

    # Intercambio
    E_ex_x = -J * np.sum(S * S_x)
    E_ex_y = -J * np.sum(S[:, :-1, :] * S[:, 1:, :])
    E_ex = E_ex_x + E_ex_y

    # DMI en x
    E_dmi_x = D * np.sum(
        S[:, :, 2] * S_x[:, :, 0]
        - S[:, :, 0] * S_x[:, :, 2]
    )

    # DMI en y: bordes abiertos
    E_dmi_y = D * np.sum(
        S[:, :-1, 2] * S[:, 1:, 1]
        - S[:, :-1, 1] * S[:, 1:, 2]
    )

    E_dmi = E_dmi_x + E_dmi_y

    # Zeeman
    E_z = -B * np.sum(S[:, :, 2])

    # Anisotropía
    E_k = -K * np.sum(S[:, :, 2]**2)

    return E_ex + E_dmi + E_z + E_k


def minimizar_tablero_cinta(
    S,
    J=1.0,
    D=0.3,
    B=0.06,
    K=0.0,
    tol=1e-10,
    max_barridos=50000
):

    Nx, Ny = S.shape[:2]

    # Máscaras de las dos subredes
    I, J_idx = np.meshgrid(
        np.arange(Nx),
        np.arange(Ny),
        indexing="ij"
    )

    mascara_par = (I + J_idx) % 2 == 0
    mascara_impar = ~mascara_par

    E_anterior = calcular_energia_cinta(
        S, J=J, D=D, B=B, K=K
    )

    for barrido in range(1, max_barridos + 1):

        # Actualización de la subred par
        h = calcular_campo_efectivo_cinta(
            S, J=J, D=D, B=B, K=K
        )

        normas = np.linalg.norm(
            h[mascara_par], axis=-1, keepdims=True
        )

        validos = normas[:, 0] > 0
        S_par = S[mascara_par].copy()
        S_par[validos] = (
            -h[mascara_par][validos] / normas[validos]
        )
        S[mascara_par] = S_par

        # Actualización de la subred impar
        h = calcular_campo_efectivo_cinta(
            S, J=J, D=D, B=B, K=K
        )

        normas = np.linalg.norm(
            h[mascara_impar], axis=-1, keepdims=True
        )

        validos = normas[:, 0] > 0
        S_impar = S[mascara_impar].copy()
        S_impar[validos] = (
            -h[mascara_impar][validos] / normas[validos]
        )
        S[mascara_impar] = S_impar

        # Control de convergencia
        if barrido % 100 == 0 or barrido == 1:

            h = calcular_campo_efectivo_cinta(
                S, J=J, D=D, B=B, K=K
            )

            torque_max = calcular_torque_max(S, h)

            E_actual = calcular_energia_cinta(
                S, J=J, D=D, B=B, K=K
            )
			

            if E_actual > E_anterior + 1e-10:
                print(f"Advertencia: la energía aumentó "
        f"Delta E = {E_actual-E_anterior:.3e}")

            E_anterior = E_actual

            if torque_max < tol:
                print(
                    f"Convergencia en {barrido} barridos. "
                    f"E = {E_actual:.8f}, "
                    f"torque = {torque_max:.2e}"
                )
                return S, E_actual, torque_max

    print("Se alcanzó el máximo de barridos.")
    return S, E_anterior, torque_max

def graficar_configuracion(S, titulo="Configuración de espines", paso=3):

    Nx, Ny = S.shape[:2]

    x = np.arange(Nx)
    y = np.arange(Ny)
    X, Y = np.meshgrid(x, y)

    fig, ax = plt.subplots(figsize=(10, 5))

    # Componente z
    imagen = ax.imshow(
        S[:, :, 2].T,
        origin="lower",
        extent=(0, Nx, 0, Ny),
        cmap="coolwarm",
        vmin=-1,
        vmax=1,
        aspect="equal"
    )

    # Componentes en el plano xy
    ax.quiver(
        X[::paso, ::paso],
        Y[::paso, ::paso],
        S[::paso, ::paso, 0].T,
        S[::paso, ::paso, 1].T,
        color="black",
        pivot="middle"
    )

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title(titulo)

    fig.colorbar(imagen, ax=ax, label=r"$S_z$")
    plt.tight_layout()
    plt.show()


def calcular_centro_skyrmion(S):

    Nx, Ny = S.shape[:2]

    pesos = (1 - S[:, :, 2]) / 2
    suma_pesos = np.sum(pesos)

    if suma_pesos < 1e-12:
        return np.nan, np.nan

    x = np.arange(Nx)
    y = np.arange(Ny)

    # Centro circular en x
    angulos = 2 * np.pi * x / Nx

    cx = np.sum(pesos * np.cos(angulos)[:, None])
    sx = np.sum(pesos * np.sin(angulos)[:, None])

    x_centro = (np.arctan2(sx, cx) % (2*np.pi)) * Nx / (2*np.pi)

    # Centro común en y, que no es periódico
    y_centro = np.sum(pesos * y[None, :]) / suma_pesos

    return x_centro, y_centro
