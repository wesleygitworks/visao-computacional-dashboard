# ==========================================================
# Módulo responsável pelo histórico de objetos detectados
# ==========================================================


from collections import Counter


class HistoricoObjetos:

    def __init__(self):

        # Histórico dos últimos objetos detectados
        self.historico = []

        # Quantidade máxima armazenada
        self.limite = 200


    # ======================================================
    # Adiciona objetos ao histórico
    # ======================================================

    def adicionar(self, objetos):

        for objeto in objetos:

            self.historico.append(objeto["nome"])

        # Mantém somente os últimos registros
        if len(self.historico) > self.limite:

            excesso = len(self.historico) - self.limite

            self.historico = self.historico[excesso:]


    # ======================================================
    # Retorna contagem por classe
    # ======================================================

    def contagem(self):

        return Counter(self.historico)


    # ======================================================
    # Retorna lista dos mais detectados
    # ======================================================

    def mais_detectados(self, quantidade=5):

        return self.contagem().most_common(quantidade)


    # ======================================================
    # Total armazenado
    # ======================================================

    def total(self):

        return len(self.historico)


    # ======================================================
    # Limpa histórico
    # ======================================================

    def limpar(self):

        self.historico.clear()