# RoverLib

<p align="center">
<img src="./docs/assets/logo-Rover.png" alt="Logo do Projeto Rover" width="200" />
</p>

Biblioteca Python educacional para programar o **Rover**, robô do Projeto ROVER (*Robotic Optical Vehicle for Embedded Recognition*) do Departamento de Computação da UFPI, baseado em **Raspberry Pi 5**.

A RoverLib transforma o controle das rodas, a captura de imagens e a leitura de sensores em comandos simples, para que o foco das aulas fique nos conceitos de robótica, visão computacional e IA.

📖 **Documentação:** https://rover-project.github.io/Rover/

```python
from roverlib import Rover

with Rover.from_config("config.yaml") as rover:
    rover.move.forward(speed=50, duration=2)       # anda 2 segundos
    frame = rover.camera.get_frame()               # captura uma imagem
    if rover.lidar.is_obstacle(30):                # algo a menos de 30 cm?
        rover.move.stop()
```

## Destaques

- **Mesmo código no PC e no Rover:** sem a Raspberry Pi, os motores são simulados e a câmera usa a webcam.
- **Configuração em `config.yaml`:** pinos, calibração, câmera, Lidar e pan-tilt fora do código.
- **CLI para projetos:** `rover new` cria um projeto com exemplos; `rover run` o executa.
- **Visão computacional:** segmentação por cor e detecção de círculos e linhas com OpenCV.
- **Sensores e atuadores:** Lidar TF-Luna (`get_distance()`, `is_obstacle()`), giroscópio MPU6050 (`get_yaw()`) e pan-tilt da câmera (`pan_right()`, `tilt_to()`).

## Início rápido

```bash
git clone https://github.com/Rover-Project/Rover.git
pip install "./Rover/roverlib[cli]"
rover new meu_projeto
cd meu_projeto
rover run
```

> A RoverLib ainda não está publicada no PyPI. Não use `pip install roverlib`: esse nome no PyPI pertence a outro projeto, e o comando instala outro pacote.

No `config.yaml` criado pelo `rover new`, as seções `camera:`, `lidar:`, `imu:` e `pan_tilt:` vêm comentadas: remova os `#` para usar esses componentes.

No PC, a saída mostra os motores simulados. Na Raspberry Pi, o mesmo projeto move o Rover. Para testar na Raspberry Pi sem mover as rodas: `ROVER_SIMULATE=1 rover run`.

Instalação na Raspberry Pi (câmera, GPIO, UART): veja o guia de [Instalação](docs/instalacao.md) ou use o script `rover_setup.sh`.

## Hardware

| Componente | Modelo |
|---|---|
| Computador | Raspberry Pi 5 |
| Motores | 2 motores DC com ponte-H L298N |
| Câmera | Arducam IMX519 (16 MP, autofoco), pela Picamera2 |
| Distância | Lidar TF-Luna (UART) |
| Servos da câmera (pan-tilt) | PAN 360° + TILT 180° via PCA9685 (I²C) |
| Giroscópio | MPU6050 (I²C, no mesmo barramento do PCA9685) |

## Estrutura do repositório

```
Rover/
├── roverlib/            # a biblioteca (pacote Python, instalado a partir desta pasta)
│   └── src/roverlib/
│       ├── rover.py     # classe Rover (ponto de entrada)
│       ├── modules/     # movimento (Robot, PID), pan-tilt da câmera, visão e processamento de imagem
│       ├── plugins/     # drivers: motor, câmera, Lidar, servos (PCA9685), giroscópio (MPU6050), GPIO (pin)
│       ├── cli/         # comando `rover` e template do `rover new`
│       └── utils/       # Config
├── examples/            # projetos completos (seguir linha, seguir bola, câmera que acompanha objetos, Lidar, YOLO...)
├── tutoriais/           # scripts da trilha "Aprender com o Rover" (aulas 1 a 6)
├── docs/                # documentação (MkDocs)
├── assets/              # material de referência (câmeras Arducam, manual da Picamera2, pinagem da GPIO e da L298N)
├── CHANGELOG.md         # histórico de mudanças
├── mkdocs.yml
└── rover_setup.sh       # setup da Raspberry Pi
```

## Documentação

- [Instalação](docs/instalacao.md)
- [Primeiro projeto](docs/primeiro-projeto.md): tutorial sem precisar do robô
- [Configuração (`config.yaml`)](docs/configuracao.md)
- [Giroscópio](docs/giroscopio.md)
- [Exemplos](docs/exemplos.md)
- [Como cada plugin foi implementado](roverlib/src/roverlib/plugins/README.md)
- [Arquitetura](docs/arquitetura.md)
- [Referência da API](https://rover-project.github.io/Rover/api/rover/) (gerada a partir do código)

Para ver a documentação localmente:

```bash
pip install mkdocs-material "mkdocstrings[python]"
mkdocs serve
```

## Desenvolvimento

```bash
cd roverlib
pip install -e .[cli,dev]
python -m pytest                 # testes do PC (sem hardware)
python -m pytest -m hardware     # na Raspberry Pi
```

Os testes que exigem a Raspberry Pi são marcados com `@pytest.mark.hardware` e ficam fora da execução padrão.
Para criar um plugin novo, siga o [padrão de plugins](roverlib/src/roverlib/plugins/README.md).

## Licença

[MIT](roverlib/LICENSE). Contribuições são bem-vindas: abra uma *issue* ou um *pull request*.
