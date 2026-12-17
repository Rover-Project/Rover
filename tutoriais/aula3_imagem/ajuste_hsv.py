"""
Aula 3 - Ajuste interativo de limiares HSV com a câmera.

Abre a câmera (webcam no PC, câmera do Rover na Raspberry Pi) e mostra a máscara
de segmentação ao vivo. Use os controles deslizantes para encontrar a faixa HSV de
um objeto. 'q' sai e imprime os valores escolhidos.

O vermelho fica nas duas pontas da escala de matiz (perto de 0 e de 179). Para
pegá-lo, deixe "H min" maior que "H max" (por exemplo, 170 e 10): a máscara passa
a ser a união dos intervalos [H min, 179] e [0, H max].

Executar (na pasta tutoriais/):  python aula3_imagem/ajuste_hsv.py
Precisa de uma câmera e de uma tela (não funciona por SSH sem interface gráfica).
"""
from pathlib import Path

import cv2

from roverlib import Rover

CONFIG = Path(__file__).resolve().parents[1] / "config_visao.yaml"
JANELA = "Ajuste HSV"
CONTROLES = [("H min", 170, 179), ("H max", 10, 179), ("S min", 120, 255),
             ("S max", 255, 255), ("V min", 50, 255), ("V max", 255, 255)]


def segmentar(hsv, h_min, h_max, s_min, s_max, v_min, v_max):
    """
    Máscara dos pixels dentro da faixa HSV.

    Se h_min > h_max, a faixa de matiz "dá a volta" na escala (caso do vermelho):
    a máscara é a união de [h_min, 179] e [0, h_max].
    """
    if h_min <= h_max:
        return cv2.inRange(hsv, (h_min, s_min, v_min), (h_max, s_max, v_max))
    parte_alta = cv2.inRange(hsv, (h_min, s_min, v_min), (179, s_max, v_max))
    parte_baixa = cv2.inRange(hsv, (0, s_min, v_min), (h_max, s_max, v_max))
    return cv2.bitwise_or(parte_alta, parte_baixa)


if __name__ == "__main__":
    with Rover.from_config(CONFIG) as rover:
        camera = rover.camera            # erro claro se não houver câmera
        camera.set_format("hsv")         # a câmera já entrega os frames em HSV

        cv2.namedWindow(JANELA)
        for nome, inicial, maximo in CONTROLES:
            cv2.createTrackbar(nome, JANELA, inicial, maximo, lambda _: None)

        while True:
            hsv = camera.get_frame()
            if hsv is None:
                continue
            v = [cv2.getTrackbarPos(nome, JANELA) for nome, _, _ in CONTROLES]
            mascara = segmentar(hsv, *v)

            cv2.imshow(JANELA, mascara)
            cv2.imshow("Camera", cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR))
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        if v[0] <= v[1]:
            print(f"Faixa escolhida: inferior=({v[0]}, {v[2]}, {v[4]})  superior=({v[1]}, {v[3]}, {v[5]})")
        else:
            print("Faixa escolhida (matiz dá a volta na escala, dois intervalos):")
            print(f"  inferior=({v[0]}, {v[2]}, {v[4]})  superior=(179, {v[3]}, {v[5]})")
            print(f"  inferior=(0, {v[2]}, {v[4]})  superior=({v[1]}, {v[3]}, {v[5]})")
        cv2.destroyAllWindows()
