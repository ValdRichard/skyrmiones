
import numpy as np

#Q1 carga_topologica, calcula Q discretizando la integral

def calcular_quiralidad(S, a=1.0):
    """
    Calcula la densidad local de quiralidad escalar:
    chi = S . (dS/dx x dS/dy)

    Usa diferencias finitas centradas y condiciones
    de contorno periódicas.
    """

    dS_dx = (
        np.roll(S, -1, axis=0) -
        np.roll(S, 1, axis=0)
    ) / (2*a)

    dS_dy = (
        np.roll(S, -1, axis=1) -
        np.roll(S, 1, axis=1)
    ) / (2*a)

    producto_vectorial = np.cross(dS_dx, dS_dy)

    chi = np.sum(S * producto_vectorial, axis=-1)

    return chi


def calcular_carga_topologica(S, a=1.0):
    """
    Calcula Q = (1/4pi) integral chi dx dy.
    """

    chi = calcular_quiralidad(S, a=a)

    Q = np.sum(chi) * a**2 / (4*np.pi)

    return Q


def clasificar_carga(Q, eps_Q=0.15):  

#Para que diferencie cuando es un skyr y cuando no, esp_Q es la toleracia de si es o no un skyrm. Pq como es númerico no va a dar siempre +-1

    if abs(Q - 1) < eps_Q:
        return "+1"

    elif abs(Q + 1) < eps_Q:
        return "-1"

    elif abs(Q) < eps_Q:
        return "0"

    else:
        return "Otro"


def color_carga(categoria):

    colores = {
        "+1": "pink",
        "-1": "purple",
        "0": "gray",
        "Otro": "orange",
        "No convergió": "black"
    }

    return colores[categoria]

#Q2 carga_topologica_BL, calcula Q utilizando el método de Berg y Luscher: calcula el ángulo sólido a partir de tres espines que forman los vértices de un triángulo esférico.

def calcular_angulo_solido(u, v, w):
    """
    Calcula el ángulo sólido orientado de un triángulo esférico
    cuyos vértices son los vectores unitarios u, v y w.

    Fórmula de Berg y Lüscher.
    """

    T = np.sum(u * np.cross(v, w), axis=-1)

    D = (
        1
        + np.sum(u * v, axis=-1)
        + np.sum(v * w, axis=-1)
        + np.sum(w * u, axis=-1)
    )

    omega = 2 * np.arctan2(T, D)

    return omega

def calcular_densidad_topologica_BL(S):
    """
    Calcula la contribución local a la carga topológica
    mediante la construcción de Berg y Lüscher.

    Cada plaqueta se divide en dos triángulos esféricos, por lo que tienen dos vértices (espines) en común.
    """

    # Vértices de cada plaqueta
    s1 = S
    s2 = np.roll(S, -1, axis=0)
    s3 = np.roll(np.roll(S, -1, axis=0), -1, axis=1)
    s4 = np.roll(S, -1, axis=1)

    # Ángulos sólidos de los dos triángulos
    omega1 = calcular_angulo_solido(s1, s2, s3)
    omega2 = calcular_angulo_solido(s1, s3, s4)

    # Contribución topológica de cada plaqueta
    q_local = (omega1 + omega2) / (4*np.pi)

    return q_local

def calcular_carga_topologica_BL(S):
    """
    Calcula la carga topológica total mediante
    el método geométrico de Berg y Lüscher.
    """

    q_local = calcular_densidad_topologica_BL(S)

    Q = np.sum(q_local)

    return Q

def calcular_radio_efectivo(S, a=1.0):
    """
    Calcula el radio efectivo del skyrmion:

    R = sqrt[ a²/(2*pi) * sum_i (1 - Sz_i²) ]

    S: configuración de espines.
    a: constante de red.
    """

    Sz = S[:, :, 2]

    R = a * np.sqrt(
        np.sum(1 - Sz**2) / (2*np.pi)
    )

    return R
