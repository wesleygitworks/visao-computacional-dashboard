# ==========================================================
# Vision AI Dashboard
# Arquivo Principal
# ==========================================================

import cv2

from modules.camera import iniciar_camera
from modules.detector import detectar_objetos
from modules.dashboard import desenhar_dashboard
from modules.graficos import desenhar_grafico
from modules.estatisticas import ContadorFPS
from modules.historico import HistoricoObjetos


# ==========================================================
# Inicialização
# ==========================================================

camera = iniciar_camera()

contador_frames = 0

contador_fps = ContadorFPS()

historico = HistoricoObjetos()


cv2.namedWindow(
    "Vision AI Dashboard",
    cv2.WINDOW_NORMAL
)

cv2.resizeWindow(
    "Vision AI Dashboard",
    1280,
    720
)


# ==========================================================
# Loop principal
# ==========================================================

while True:

    sucesso, frame = camera.read()

    if not sucesso:
        break

    contador_frames += 1

    fps = contador_fps.atualizar()

    # Detecta objetos
    objetos, resultados = detectar_objetos(frame)

    # Atualiza histórico
    historico.adicionar(objetos)

    # Desenha caixas do YOLO
    frame = resultados[0].plot()

    # Dashboard
    frame = desenhar_dashboard(
        frame=frame,
        objetos=objetos,
        contador_frames=contador_frames,
        fps=fps,
        historico=historico
    )

    # Gráficos
    frame = desenhar_grafico(
        frame,
        historico
    )

    # Exibe
    cv2.imshow(
        "Visao Computacional",
        frame
    )

    tecla = cv2.waitKey(1)

    if tecla == ord("q"):
        break


# ==========================================================
# Finalização
# ==========================================================

camera.release()

cv2.destroyAllWindows()