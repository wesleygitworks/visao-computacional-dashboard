# ==========================================================
# Módulo responsável pela Inteligência Artificial
# Detecção de objetos com YOLO
# ==========================================================


# Importa o modelo YOLO
from ultralytics import YOLO


# ==========================================================
# Carregamento do modelo
# ==========================================================

# Carrega o modelo treinado.
# Na primeira execução ele baixa o arquivo automaticamente.
modelo = YOLO("yolov8n.pt")


# ==========================================================
# Função responsável por analisar uma imagem
# ==========================================================

def detectar_objetos(frame):

    # Envia o frame para a inteligência artificial
    resultados = modelo(frame)

    # Pega o primeiro resultado
    resultado = resultados[0]

    # Pega todas as caixas detectadas
    boxes = resultado.boxes


    objetos = []


    # Percorre cada objeto encontrado
    for box in boxes:

        # ID da classe detectada
        classe = int(box.cls[0])


        # Nome do objeto
        nome = modelo.names[classe]


        # Porcentagem de confiança
        confianca = float(box.conf[0])


        # Coordenadas da caixa
        coordenadas = box.xyxy[0]


        x1 = int(coordenadas[0])
        y1 = int(coordenadas[1])
        x2 = int(coordenadas[2])
        y2 = int(coordenadas[3])


        # Guarda todas as informações do objeto
        objetos.append(
            {
                "nome": nome,
                "confianca": confianca,
                "x1": x1,
                "y1": y1,
                "x2": x2,
                "y2": y2
            }
        )


    # Retorna todos os objetos encontrados
    return objetos, resultados