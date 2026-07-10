# ==========================================================
# Módulo responsável pelo controle da câmera
# ==========================================================

# Importa a biblioteca OpenCV
import cv2


# ==========================================================
# Função que cria e configura a câmera
# ==========================================================

def iniciar_camera():

    # Abre a webcam padrão do computador
    camera = cv2.VideoCapture(0)

    # Define resolução desejada
    camera.set(
        cv2.CAP_PROP_FRAME_WIDTH,
        1920
    )

    camera.set(
        cv2.CAP_PROP_FRAME_HEIGHT,
        1080
    )

    # Retorna a câmera pronta para uso
    return camera