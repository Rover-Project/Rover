# CircleDetect

Sistema de detecção robusta de círculos em tempo real usando visão computacional.
O projeto utiliza segmentação por cor, Transformada de Hough, detecção por contornos (Canny) e um método de votação para melhorar a confiabilidade da detecção.

A detecção é suavizada ao longo do tempo utilizando um histórico da posição do círculo, reduzindo ruídos entre frames.

**Detecta apenas objetos VERMELHOS** (a segmentação por cor usa a faixa do vermelho no HSV). Use, por exemplo, uma tampa, bola ou disco vermelho.

Durante a execução, `s` salva `frame.jpg` e `mascara.jpg` (útil para entender falhas de detecção) e `q` encerra.

# Estrutura 
```bash
circleDetect/
│
├── config.yaml
├── main.py
├── README.md
└── src/
    ├── __init__.py
    └── detector.py

```

## config.yaml
Arquivo de configuração da câmera. Facilidando a manipulação dos parâmetros sem necessidade de alteração diretamente no código.

```Yaml
camera:
  fps: 30
  vertical_flip: false    # true se a imagem aparecer de cabeça para baixo
  horizontal_flip: false  # true se a imagem aparecer espelhada
  brigh: 0.25
  saturation: 1
  contrast: 1
```
Esse arquivo define:
- taxa de frames
- inversão vertical e horizontal da imagem
- brilho
- contraste
- saturação

A resolução não está no config: o exemplo usa 640x640. Se quiser mudá-la, acrescente `resolution: {h: ..., w: ...}` dentro de `camera`.

Os flips, o brilho, o contraste e a saturação valem só para a câmera da Raspberry Pi; na webcam são ignorados.

## Câmera

Não há opção para escolher a câmera. O exemplo tenta, nesta ordem:
1. `AfCamera` (câmera da Raspberry Pi com autofoco contínuo);
2. `Camera` (câmera da Raspberry Pi sem autofoco);
3. `Webcam` (no PC).

Assim, roda tanto na Raspberry Pi quanto no PC com uma webcam.

# Dependências 
Principais bibliotecas utilizadas:
- Python 3.10+
- OpenCV
- NumPy

Além disso o projeto depende da biblioteca do projeto:
```bash
roverlib
```
que fornece:
- interface de câmera
- processamento de imagem
- módulos de visão computacional

# Fluxo Geral do sistema 
O fluxo principal da aplicação é:
```bash
Captura do frame
        ↓
Segmentação por cor dupla (imagem original + cópia escurecida com gamma=1.9)
        ↓
Detecção de círculo (Hough)
        ↓
Detecção de círculo (Contorno/Canny)
        ↓
Votação entre métodos
        ↓
Suavização temporal
        ↓
Desenho da detecção no frame
```

# Como usar 
Dentro da pasta do exemplo:

```bash
cd examples/circleDetect
python main.py
```

Ou, a partir da raiz do repositório:

```bash
python -m examples.circleDetect.main
```

