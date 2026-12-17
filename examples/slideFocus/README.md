# SlideFocus
Sistema de ajuste de foco de forma manual utilizando o teclado.

**Só roda na Raspberry Pi**: exige a câmera com autofoco (`AfCamera`, Picamera2), aqui em modo de foco manual. Não há fallback para webcam; no PC, o programa avisa que a câmera não pôde ser iniciada e encerra.

# Estrutura
```bash
slideFocus/
│
├── config.yaml
├── main.py
├── README.md
└── src/
    ├── __init__.py
    └── focus_controller.py
```

## config.yaml
Arquivo de configuração da câmera. Facilidando a manipulação dos parâmetros sem necessidade de alteração diretamente no código.

```Yaml
camera:
  fps: 30
  resolution:
    h: 720
    w: 1280
  vertical_flip: false    # true se a imagem aparecer de cabeça para baixo
  horizontal_flip: false  # true se a imagem aparecer espelhada
  brigh: 0 # Brilho
  contrast: 1 # Contraste 
  saturation: 1 # Saturação
```
Esse arquivo define:
- resolução da câmera (obrigatória)
- taxa de frames (ainda não usada pelo exemplo)
- inversão vertical e horizontal da imagem
- brilho
- contraste
- saturação

# Dependências 
Principais dependências utilizadas:
- Python
- OpenCV (janela da imagem e leitura das teclas)
- Picamera2 e libcamera (já vêm no Raspberry Pi OS)

Além disso o projeto depende da biblioteca do projeto:
```bash
roverlib
```
que fornece:
- interface de câmera
- processamento de imagem
- módulos de visão computacional

# Como usar 
Dentro da pasta do exemplo:

```bash
cd examples/slideFocus
python main.py
```

Ou, a partir da raiz do repositório:

```bash
python -m examples.slideFocus.main
```


# Manipulção do foco 
Teclas de aceitas:

- Tecla `w`: Aumenta o foco, aproximando do objeto de interesse.
- Tecla `s`: Diminui o foco, distânciando do objeto de interesse.
- Tecla `q`: Usada para sair do programa.

A posição do foco vai de 0 a 10, em passos de 1, e começa em 0. Cada valor novo aparece no terminal.
