# ==========================================================
# Módulo responsável pelos gráficos do dashboard
# ==========================================================

import cv2
import math


# ==========================================================
# Gráfico principal
# ==========================================================

def desenhar_grafico(frame, historico):

    altura, largura = frame.shape[:2]

    # Posição do painel
    painel_x = largura - 300

    # ======================================================
    # GRÁFICO DE BARRAS
    # ======================================================

    dados = historico.mais_detectados(5)

    x = painel_x + 20
    y = 430

    cv2.putText(
        frame,
        "TOP OBJETOS",
        (x, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 255),
        2
    )

    y += 30

    if len(dados) == 0:

        cv2.putText(
            frame,
            "Sem dados",
            (x, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (180, 180, 180),
            1
        )

    else:

        maior = max(contagem for _, contagem in dados)

        for nome, contagem in dados:

            barra = int((contagem / maior) * 180)

            cv2.putText(
                frame,
                nome,
                (x, y + 15),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                (255, 255, 255),
                1
            )

            cv2.rectangle(
                frame,
                (x + 85, y),
                (x + 85 + barra, y + 18),
                (0, 255, 0),
                -1
            )

            cv2.rectangle(
                frame,
                (x + 85, y),
                (x + 85 + 180, y + 18),
                (80, 80, 80),
                1
            )

            cv2.putText(
                frame,
                str(contagem),
                (x + 275, y + 15),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                (255, 255, 255),
                1
            )

            y += 30

    # ======================================================
    # GRÁFICO DE PIZZA
    # ======================================================

    centro = (painel_x + 150, altura - 120)

    raio = 60

    total = historico.total()

    if total == 0:
        return frame

    cores = [
        (0, 255, 255),
        (0, 255, 0),
        (255, 0, 0),
        (255, 255, 0),
        (255, 0, 255),
    ]

    inicio = 0

    for indice, (nome, quantidade) in enumerate(dados):

        angulo = int((quantidade / total) * 360)

        cv2.ellipse(
            frame,
            centro,
            (raio, raio),
            0,
            inicio,
            inicio + angulo,
            cores[indice % len(cores)],
            -1
        )

        inicio += angulo

    cv2.circle(
        frame,
        centro,
        25,
        (40, 40, 40),
        -1
    )

    cv2.putText(
        frame,
        "TOP",
        (centro[0] - 18, centro[1] + 5),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.45,
        (255, 255, 255),
        1
    )

    return frame