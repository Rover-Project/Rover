"""
Testes do VisionModule.detect_obstacle com imagens sintéticas (não precisa de câmera).

Na pasta roverlib/:
    python -m pytest src/roverlib/modules/vision/tests/test_obstacle.py
"""
import cv2
import numpy as np

from roverlib.modules.vision.visionModule import VisionModule

VERDE = ((35, 100, 100), (85, 255, 255))


def cena(cor_bgr=None):
    img = np.zeros((480, 640, 3), np.uint8)  # fundo preto
    if cor_bgr is not None:
        cv2.rectangle(img, (100, 100), (200, 200), cor_bgr, -1)  # 10.000 px
    return img


def test_vermelho_padrao():
    vision = VisionModule((640, 480))
    assert vision.detect_obstacle(cena((0, 0, 220)))[0]


def test_cor_escolhida():
    vision = VisionModule((640, 480))
    assert vision.detect_obstacle(cena((0, 200, 0)), color_range=VERDE)[0]


def test_cor_escolhida_ignora_fundo_preto():
    vision = VisionModule((640, 480))
    assert not vision.detect_obstacle(cena(), color_range=VERDE)[0]


def test_cor_escolhida_ignora_outras_cores():
    vision = VisionModule((640, 480))
    assert not vision.detect_obstacle(cena((0, 0, 220)), color_range=VERDE)[0]


def test_frame_none():
    vision = VisionModule((640, 480))
    assert vision.detect_obstacle(None) == (False, None)
