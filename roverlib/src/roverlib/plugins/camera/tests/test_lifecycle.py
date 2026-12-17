"""
Testes de gravação, encerramento e foco da Camera/AfCamera, sem hardware.

A Picamera2 é simulada com MagicMock: os testes conferem quais chamadas a RoverLib
faz a ela. O comportamento real (vídeo gravado, câmera liberada) só é confirmado na
Raspberry Pi.

Executar (na pasta roverlib/):  python -m pytest src/roverlib/plugins/camera
"""
from unittest.mock import MagicMock

import pytest

from roverlib.plugins.camera import camera as camera_module
from roverlib.plugins.camera.autoFocus import AfCamera, AfModeEnum
from roverlib.plugins.camera.camera import Camera
from roverlib.plugins.camera.exceptions import AutofocusModeInvalid, CameraNotStart


def camera_falsa(cls=Camera):
    cam = cls.__new__(cls)
    cam.runing = True
    cam.region_interest = None
    cam.picam2 = MagicMock()
    return cam


@pytest.fixture
def gravacao_falsa(monkeypatch):
    """Substitui o encoder, a saída, a qualidade, o preview e o sleep da Picamera2."""
    for nome in ("H264Encoder", "FileOutput", "Quality", "Preview"):
        monkeypatch.setattr(camera_module, nome, MagicMock(), raising=False)
    monkeypatch.setattr(camera_module, "sleep", lambda t: None)


def test_get_video_passa_a_qualidade_pelo_nome(gravacao_falsa):
    cam = camera_falsa()
    cam.get_video("video.h264", 1)
    args, kwargs = cam.picam2.start_recording.call_args
    assert len(args) == 2                                   # encoder e saída
    assert kwargs["quality"] is camera_module.Quality.HIGH  # e não como pts


def test_get_video_volta_a_capturar_e_fecha_o_preview(gravacao_falsa):
    cam = camera_falsa()
    cam.get_video("video.h264", 1)
    cam.picam2.stop_recording.assert_called_once()
    cam.picam2.stop_preview.assert_called_once()
    cam.picam2.start.assert_called_once()  # stop_recording para a câmera; ela é religada
    assert cam.isRunning()


def test_get_video_sem_preview(gravacao_falsa):
    cam = camera_falsa()
    cam.get_video("video.h264", 1, preview=False)
    cam.picam2.start_preview.assert_not_called()
    cam.picam2.stop_preview.assert_not_called()


def test_get_video_sem_start():
    cam = camera_falsa()
    cam.runing = False
    with pytest.raises(CameraNotStart):
        cam.get_video("video.h264", 1)


def test_cleanup_fecha_a_camera():
    cam = camera_falsa()
    cam.cleanup()
    cam.picam2.stop.assert_called_once()
    cam.picam2.close.assert_called_once()
    assert not cam.isRunning()


def test_set_focus_position_registra_o_modo_manual():
    cam = camera_falsa(AfCamera)
    cam.afMode = AfModeEnum.Auto
    cam.set_focus_position(3)
    assert cam.afMode == AfModeEnum.Manual
    assert cam.picam2.set_controls.call_args[0][0] == {"AfMode": AfModeEnum.Manual, "LensPosition": 3}
    with pytest.raises(AutofocusModeInvalid):  # antes passava, achando que ainda estava em Auto
        cam.stop_autofocus_cycle()
