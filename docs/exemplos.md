# Exemplos

## Exemplos do `rover new`

Todo projeto criado com `rover new` traz exemplos curtos em `src/examples/`, pensados para um primeiro contato. Execute-os dentro da pasta do projeto:

| Comando | O que faz | Precisa de |
|---|---|---|
| `python -m src.examples.quadrado` | Percorre um quadrado | motores |
| `python -m src.examples.cor_vermelha` | Destaca objetos vermelhos na imagem | seção `camera:` |
| `python -m src.examples.parar_no_obstaculo` | Anda e para perto de obstáculos | seção `lidar:` |

## Projetos completos

A pasta [`examples/`](https://github.com/Rover-Project/Rover/tree/main/examples) do repositório traz aplicações maiores. Cada uma tem `main.py`, `config.yaml`, `src/` e um `README.md`, e pode ser executada de dois jeitos (a exceção é o `mediaPiper`, descrito abaixo):

```bash
# dentro da pasta do exemplo
cd examples/circleDetect
python main.py

# ou a partir da raiz do repositório
python -m examples.circleDetect.main
```

### Visão computacional

| Exemplo | O que faz | Hardware |
|---|---|---|
| `circleDetect` | Detecta círculos **vermelhos** combinando Hough e contornos, com suavização entre frames (teste com uma bola ou tampa vermelha) | câmera ou webcam |
| `lineDetect` | Segue uma pista (duas linhas) ou uma linha única com controle proporcional. **Com erro conhecido: ainda não funciona.** | câmera + motores |
| `folowCircle` | Persegue uma bola vermelha com controle proporcional (P) na posição e no tamanho aparente (raio) do círculo | câmera + motores |
| `objectDetection` | Detecta objetos com YOLOv8n (requer o extra `[ai]`) | câmera |
| `mediaPiper` | Reconhecimento de gestos com MediaPipe (requer o extra `[ai]`). Exceção: é um script único, `testMediaPipe.py`, que lê a câmera pelo `rpicam-vid`, não usa a RoverLib e só roda na Raspberry Pi | câmera da Raspberry Pi |

O extra `[ai]` instala o `ultralytics` e o `mediapipe`. Instale-o a partir do repositório clonado, na pasta onde você executou o `git clone` (não use `pip install roverlib[ai]`: esse nome no PyPI pertence a outro projeto):

```bash
pip install "./Rover/roverlib[ai]"
```

O `mediaPiper` não tem `main.py` nem `config.yaml`. Execute-o dentro da pasta dele, porque o script carrega o modelo `gesture_recognizer.task` do diretório atual:

```bash
cd examples/mediaPiper
python testMediaPipe.py
```

### Câmera

| Exemplo | O que faz | Hardware |
|---|---|---|
| `cameraTracking` | A câmera acompanha um objeto vermelho movendo o pan-tilt (PAN 360°, TILT 180°) | câmera + servos (PCA9685) |
| `continuousFocus` | Foco automático contínuo e captura de fotos | câmera com autofoco (Arducam IMX519) |
| `slideFocus` | Ajuste manual do foco pelo teclado | câmera com autofoco (Arducam IMX519) |

### Sensores

| Exemplo | O que faz | Hardware |
|---|---|---|
| `lidarGraph` | Gráfico em tempo real de distância, força do sinal e temperatura | Lidar TF-Luna |
| `lidarAvoidance` | Desvia de obstáculos com o Lidar e uma máquina de estados | Lidar + motores |

### Controle manual

| Exemplo | O que faz | Hardware |
|---|---|---|
| `roverKeypadControl` | Dirige o Rover pelo teclado, com visualização da câmera | motores + câmera |
| `roverTkControl` | Interface gráfica (Tkinter) para testar os motores | motores |

!!! note "YOLO e MediaPipe na Raspberry Pi"
    `objectDetection` e `mediaPiper` dependem de bibliotecas grandes (`ultralytics`, `mediapipe`). Confira se há versão delas para o Python da sua Raspberry Pi antes de instalar o extra `[ai]`; o README de cada exemplo traz os passos.

!!! note "Quais exemplos rodam no PC"
    Os projetos completos foram escritos para o Rover, e a maioria cria `Camera`, `Lidar` e `Robot` diretamente. Os motores criados assim são simulados no PC, mas a câmera e o Lidar não.

    - **Rodam no PC:** `cameraTracking` (usa a classe `Rover`: webcam e servos simulados), `circleDetect` (cai na webcam quando não acha a câmera da Raspberry Pi) e `roverTkControl` (motores simulados).
    - **Precisam da câmera da Raspberry Pi:** `folowCircle`, `lineDetect` e `objectDetection` (Picamera2); `continuousFocus`, `slideFocus` e `roverKeypadControl` (câmera com autofoco); `mediaPiper` (`rpicam-vid`).
    - **Precisam do Lidar real:** `lidarGraph` e `lidarAvoidance`. Eles não usam o Lidar simulado.

## Testes de hardware

Além dos exemplos, alguns plugins trazem scripts curtos para testar uma peça isolada na Raspberry Pi, na pasta `examples/` do próprio plugin:

| Pasta | Scripts | O que testam |
|---|---|---|
| `roverlib/src/roverlib/plugins/pin/examples/` | `demo_digital.py`, `demo_hw_pwm.py`, `demo_soft_pwm.py`, `interactive.py` | saída digital, PWM por hardware e por software, e um modo interativo para escolher pino, *duty* e frequência |
| `roverlib/src/roverlib/plugins/PCAServos/examples/` | `teste_conexao.py`, `camera_pantilt.py`, `servo_key_control.py`, `servo_key_control_adafruit.py` | comunicação I²C com o PCA9685, movimento do pan-tilt e controle dos servos pelo teclado |

Execute-os na Raspberry Pi, com o ambiente virtual ativo, por exemplo `python roverlib/src/roverlib/plugins/PCAServos/examples/teste_conexao.py` na raiz do repositório. Os demos do `pin` usam o pino 17 ou 18: confira o que está ligado nele antes de rodar.
