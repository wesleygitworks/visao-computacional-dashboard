# ==========================================================
# Módulo responsável pelas estatísticas do sistema
# ==========================================================

import time


class ContadorFPS:
    """
    Calcula o FPS (Frames por Segundo) em tempo real.
    """

    def __init__(self):

        # Momento da última atualização
        self.tempo_anterior = time.time()

        # FPS atual
        self.fps = 0.0


    # ======================================================
    # Atualiza o FPS
    # ======================================================

    def atualizar(self):

        tempo_atual = time.time()

        delta = tempo_atual - self.tempo_anterior

        if delta > 0:
            self.fps = 1 / delta

        self.tempo_anterior = tempo_atual

        return self.fps


    # ======================================================
    # Retorna o FPS atual
    # ======================================================

    def obter_fps(self):

        return self.fps


    # ======================================================
    # FPS formatado
    # ======================================================

    def texto(self):

        return f"{self.fps:.1f} FPS"