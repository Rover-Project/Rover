# FolowCircle

Sistema que usa os frames capturados pela câmera para detectar e seguir uma bola vermelha. Usa o sistema base de detecção do examplo **CircleDetect**.

# Estrutura 
```bash
folowCircle/
│
├── config.yaml
├── main.py
├── README.md
│
└── src/
    ├── __init__.py
    └── follower.py

```

## config.yaml
Arquivo de configuração da câmera. Facilidando a manipulação dos parâmetros sem necessidade de alteração diretamente no código.

```Yaml
camera:
  fps: 30
  brigh: 0.25
  saturation: 1
  contrast: 1

motor:
  right: [15, 16] # in3, in4
  left: [12, 11] # in1, in2
  calibration:
    right: 1
    left: 1
```
Esse arquivo define:
- ``camera`` 
    - **resolution**: resolução da câmera
    - **fps**: taxa de frames
    - **brigh**: brilho dos frames
    - **contrast**: contraste dos frames
    - **saturation**: saturação dos frames
- ``motor``
    - **right**: pinos de sinal do motor direito 
    - **left**: pinos de sinal do motor esquerdo
    - ``calibration``
        - **right**: calibração para o motor direito
        - **left**: calibração para o motor esquerdo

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
Captura dos frames
        ↓
Segmentação por cor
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
        ↓
Controlador PID
        ↓
Ativação dos motores 
```

# Como usar 
Dentro da pasta do exemplo:

```bash
cd examples/folowCircle
python main.py
```

Ou, a partir da raiz do repositório:

```bash
python -m examples.folowCircle.main
```

