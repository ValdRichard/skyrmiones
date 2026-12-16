
import numpy as np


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
