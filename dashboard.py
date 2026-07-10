# ==========================================================
# Dashboard Vision AI
# ==========================================================

import cv2


# ==========================================================
# Dashboard principal
# ==========================================================

def desenhar_dashboard(
    frame,
    objetos,
    contador_frames,
    fps,
    historico
):

    altura, largura = frame.shape[:2]

    # ------------------------------------------------------
    # Painel lateral transparente
    # ------------------------------------------------------

    largura_painel = 320

    painel_x = largura - largura_painel

    overlay = frame.copy()

    cv2.rectangle(
        overlay,
        (painel_x, 0),
        (largura, altura),
        (25, 25, 25),
        -1
    )

    frame = cv2.addWeighted(
        overlay,
        0.55,
        frame,
        0.45,
        0
    )

    # ------------------------------------------------------
    # Título
    # ------------------------------------------------------

    x = painel_x + 20
    y = 35

    cv2.putText(
        frame,
        "Visao Computacional",
        (x, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        (0, 255, 255),
        2
    )

    y += 35

    cv2.putText(
        frame,
        "Dashboard",
        (x, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (180, 180, 180),
        1
    )

    # ------------------------------------------------------
    # Linha separadora
    # ------------------------------------------------------

    y += 20

    cv2.line(
        frame,
        (x, y),
        (largura - 20, y),
        (70, 70, 70),
        1
    )

    y += 35

    # ------------------------------------------------------
    # FPS
    # ------------------------------------------------------

    cor = (0, 255, 0)

    if fps < 20:
        cor = (0, 0, 255)

    elif fps < 35:
        cor = (0, 255, 255)

    cv2.putText(
        frame,
        f"FPS: {fps:.1f}",
        (x, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        cor,
        2
    )

    y += 35

    cv2.putText(
        frame,
        f"Frames: {contador_frames}",
        (x, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.60,
        (255, 255, 255),
        2
    )

    y += 35

    cv2.putText(
        frame,
        f"Objetos agora: {len(objetos)}",
        (x, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.60,
        (0, 255, 0),
        2
    )

    y += 35

    cv2.putText(
        frame,
        f"Historico: {historico.total()}",
        (x, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.60,
        (255, 255, 255),
        2
    )

    # ------------------------------------------------------
    # Barra separadora
    # ------------------------------------------------------

    y += 25

    cv2.line(
        frame,
        (x, y),
        (largura - 20, y),
        (70, 70, 70),
        1
    )

    y += 30

    cv2.putText(
        frame,
        "OBJETOS DETECTADOS",
        (x, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 0),
        2
    )

    y += 30

    # ------------------------------------------------------
    # Lista dos objetos
    # ------------------------------------------------------

    if len(objetos) == 0:

        cv2.putText(
            frame,
            "Nenhum objeto",
            (x, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (170, 170, 170),
            1
        )

    else:

        for objeto in objetos[:6]:

            nome = objeto["nome"]

            confianca = objeto["confianca"] * 100

            cv2.putText(
                frame,
                nome,
                (x, y + 15),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.50,
                (255, 255, 255),
                1
            )

            largura_barra = int((confianca / 100) * 180)

            cv2.rectangle(
                frame,
                (x + 90, y),
                (x + 90 + 180, y + 18),
                (60, 60, 60),
                1
            )

            if confianca >= 80:
                cor = (0, 255, 0)

            elif confianca >= 50:
                cor = (0, 255, 255)

            else:
                cor = (0, 0, 255)

            cv2.rectangle(
                frame,
                (x + 90, y),
                (x + 90 + largura_barra, y + 18),
                cor,
                -1
            )

            cv2.putText(
                frame,
                f"{confianca:.1f}%",
                (x + 95, y + 14),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.40,
                (0, 0, 0),
                1
            )

            y += 30

    return frame