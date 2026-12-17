# RoverLib

Biblioteca Python educacional para programar o **Rover**, robô do Projeto ROVER (UFPI) baseado em Raspberry Pi 5: controle das rodas, câmera, visão computacional e sensores em comandos simples.

```python
from roverlib import Rover

with Rover.from_config("config.yaml") as rover:
    rover.move.forward(speed=50, duration=2)
    frame = rover.camera.get_frame()
    if rover.lidar.is_obstacle(30):
        rover.move.stop()
```

O mesmo código roda **no PC** (motores simulados e webcam) e **no Rover** (GPIO, Picamera2, Lidar TF-Luna).

## Início rápido

A RoverLib ainda não está publicada no PyPI. Instale a partir do repositório:

```bash
git clone https://github.com/Rover-Project/Rover.git
pip install "./Rover/roverlib[cli]"
rover new meu_projeto
cd meu_projeto
rover run
```

Não use `pip install roverlib`: esse nome no PyPI pertence a outro projeto, e o comando instala outro pacote.

Extras opcionais: `[ai]` (YOLOv8 e MediaPipe), instalado com `pip install "./Rover/roverlib[ai]"`, e `[dev]` (pytest, black, ruff).

## Links

- Documentação: https://rover-project.github.io/Rover/
- Código-fonte e exemplos: https://github.com/Rover-Project/Rover
