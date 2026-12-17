# **_DOCUMENTAÇÃO - USO DO YOLOV8n PARA DETECÇÃO DE OBJETOS_**

## **_INTRODUÇÃO_**

Neste script, utilizamos o modelo **YOLOV8n** a partir da lib **ultralytics** para uma detecção em tempo real de um objeto no campo de visão da câmera e sua posição.

## **_SOBRE O SCRIPT_**

O código fica em `src/detector.py` (classe `YoloDetectorApp`) e `src/decision.py` (classe `ObjectDecision`).

### INICIALIZAÇÃO:

Inicia a câmera da Raspberry Pi (`Camera`, Picamera2) em 640x640, com brilho, contraste e saturação do `config.yaml`. Não há fallback para webcam: **o exemplo só roda na Raspberry Pi**.

Depois cria os motores (`Robot`) com os pinos e a calibração de `gpio.motor` e carrega o modelo `yolov8n.pt` da pasta do exemplo com a lib **ultralytics**:

```python
self.model = YOLO(str(model_path))
```

O Rover **começa pausado**: a detecção aparece na tela, mas as rodas só se movem depois de `c`.

### LOOP PRINCIPAL:

Em um loop infinito, adquirimos os frames providos da câmera e fazemos a inferência do modelo **YOLOv8**, só com as classes de interesse do COCO:

```python
results = self.model.predict(frame, conf=0.5, classes=self.target_objects, verbose=False)
```

Cada objeto detectado é classificado em um de dois grupos:

| Grupo | Classes (COCO) | Situação |
|---|---|---|
| Evitar | pessoa (0), banco (13), mochila (24), bolsa (26), cadeira (56), laptop (63), teclado (66), celular (67) | desvia |
| Perseguir | garrafa (39), copo (41), mouse (64), livro (73) | persegue |

A decisão usa o objeto **mais próximo** (a maior caixa). `ObjectDecision.decision()` calcula o erro horizontal (centro da caixa menos o centro da imagem, positivo com o objeto à direita) e devolve as velocidades das rodas:

| Situação | Movimento |
|---|---|
| Objeto a perseguir | anda para a frente (velocidade 35) virando na direção dele, com controle proporcional |
| Objeto a evitar perto do centro (menos de 80 px) | gira no lugar para o lado oposto ao do objeto |
| Objeto a evitar fora do caminho | segue em frente devagar |
| Nenhum objeto | para |

Teclas, na janela da imagem: `c` inicia o movimento, `p` pausa e `q` encerra. No frame aparecem as caixas, o FPS, a situação e o erro.

Antes de soltar o Rover no chão, confira o sentido do giro com ele suspenso (rodas no ar): com um objeto a perseguir à direita da imagem, a roda esquerda deve girar mais rápido. Se acontecer o contrário, troque os pinos `left` e `right` em `gpio.motor`.

### CONFIG.YAML:

```yaml
camera:
  fps: 30
  brigh: 0.25
  saturation: 1
  contrast: 1

gpio:
  motor:
    right: [17, 26] # in3, in4
    left: [25, 16] # in1, in2
    calibration:
      right: 1
      left: 1
```

## **_EXECUTANDO O SCRIPT_**:

### INSTALAÇÃO DE LIBS ESPECÍFICAS:

Por conta das enormes libs requisitadas na instalação, tentar baixar o ultralytics diretamente em um sistema operacional Linux (Como a Raspberry Pi5) não é possível. Rode os seguintes comandos no terminal da Rasp:

1. Garanta que Rasp e python estejam plenamente atualizadas:

```bash
sudo apt update
sudo apt install build-essential python3-dev
```

2. Para a compilação do SciPy na Rasp, precisamos baixar a lib gfortran:

```bash
sudo apt install gfortran
```

3. Para cálculos de algebra linear de alta performance executados pelo SciPy e pelo numpy, precisamos das libs **openblas** e **lapack**:

```bash
sudo apt install libopenblas-dev liblapack-dev
```

4. Para evitar erros do SSL, instalamos gerenciadores de Build do próprio sistema:

```bash
sudo apt install cmake ninja-build
```

5. Por fim, instale algumas libs de visão computacional requisitadas pelo openCV para que não vem instaladas por padrão:

```bash
sudo apt install libjpeg-dev libpng-dev libtiff-dev libavcodec-dev libavformat-dev libswscale-dev libv4l-dev libxvidcore-dev libx264-dev
```

### INSTALANDO O ULTRALYTICS:

Finalmente, instale a roverlib com o extra `[ai]`, que traz o ultralytics (e o mediapipe). A biblioteca ainda não está no PyPI (`pip install roverlib` instala outro pacote), então instale a partir do repositório clonado (https://github.com/Rover-Project/Rover):

```bash
pip install "./Rover/roverlib[ai]"
```

### EXECUTANDO O SCRIPT

Com a câmera conectada à Raspberry Pi, execute dentro da pasta do exemplo:

```bash
cd examples/objectDetection
python main.py
```

Ou, a partir da raiz do repositório:

```bash
python -m examples.objectDetection.main
```

## ESTRUTURA
```bash
objectDetection/
│
├── config.yaml
├── main.py
├── README.md
├── yolov8n.pt
└── src/
    ├── __init__.py
    ├── decision.py
    └── detector.py
```
