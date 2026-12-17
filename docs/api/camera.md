# Câmera

Use `open_camera()` (ou a seção `camera:` do `config.yaml`) para obter a câmera certa automaticamente: `Camera` na Raspberry Pi, `Webcam` no PC.

Mais detalhes e exemplos no [README do plugin de câmera](https://github.com/Rover-Project/Rover/tree/main/roverlib/src/roverlib/plugins/camera).

::: roverlib.plugins.camera.factory.open_camera

::: roverlib.plugins.camera.camera.Camera

::: roverlib.plugins.camera.autoFocus.AfCamera

### Modos e velocidade do foco

Usados nos parâmetros `afMode` e `afSpeed` da `AfCamera` e nos métodos `set_afMode()` e `set_afSpeed()`.

```python
from roverlib.plugins.camera.autoFocus import AfCamera, AfModeEnum, AfSpeedEnum

cam = AfCamera(height=720, width=1280, afMode=AfModeEnum.Auto, afSpeed=AfSpeedEnum.Fast)
```

::: roverlib.plugins.camera.autoFocus.AfModeEnum

::: roverlib.plugins.camera.autoFocus.AfSpeedEnum

::: roverlib.plugins.camera.webcam.Webcam

::: roverlib.plugins.camera.formats.CameraFormat
