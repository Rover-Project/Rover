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

gpio:
  motor:
    right: [17, 26] # in3, in4
    left: [25, 16] # in1, in2
    calibration:
      right: 1
      left: 1
```
Esse arquivo define:
- ``camera`` (a resolução é fixa no código, 640x640, e o `fps` não é usado)
    - **brigh**: brilho dos frames
    - **contrast**: contraste dos frames
    - **saturation**: saturação dos frames
- ``gpio.motor``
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
Segmentação por cor dupla (imagem original + cópia escurecida)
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
Controle proporcional (P)
        ↓
Ativação dos motores 
```

## Controle e busca

O controle é só **proporcional** (`controller_P` da classe `PID`; as partes integral e derivativa não são usadas):
- o erro horizontal (distância do círculo ao centro da imagem) faz o Rover girar na direção do círculo;
- o erro do raio (o quanto o círculo ainda está pequeno, ou seja, longe) faz o Rover avançar;
- quando o raio chega a 100 pixels (círculo perto), os motores param.

Sem círculo detectado:
- se ainda não viu nenhum círculo, gira no lugar procurando;
- se perdeu o círculo e há muito vermelho na imagem (objeto muito perto), para;
- senão, gira para o lado em que viu o círculo pela última vez.

## Câmera e hardware

**Só roda na Raspberry Pi**: usa a câmera da Raspberry Pi (`Camera`, Picamera2), sem fallback para webcam, e os motores do Rover.

## Teclas

O programa **começa pausado** (motores parados). Na janela da imagem:
- `c`: começa (ou retoma) a perseguição;
- `p`: pausa e para os motores;
- `q`: encerra.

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

