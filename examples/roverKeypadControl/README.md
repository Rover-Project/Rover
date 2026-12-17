# RoverKeypadControl
Um controle para o Rover via teclado, com a vizualização dos frames da câmera.

A câmera é obrigatória: o exemplo usa a câmera da Raspberry Pi com autofoco (`AfCamera`, Picamera2), sem fallback para webcam. Por isso **só roda na Raspberry Pi**. As teclas são lidas pela janela da imagem, então ela precisa estar em foco.

# Estrutura 
```bash
roverKeypadControl/
│
├── config.yaml
├── main.py
├── README.md
└── src/
    ├── __init__.py
    └── keypad_controller.py
```

## config.yaml
Arquivo de configuração do hardware. Facilidando a manipulação dos parâmetros sem necessidade de alteração diretamente no código.

```Yaml
camera:
  fps: 30
  resolution: # tamanho da imagem mostrada na janela
    h: 640
    w: 640
  vertical_flip: false
  horizontal_flip: false
  brigh: 0 # Brilho
  contrast: 1 # Contraste 
  saturation: 1 # Saturação

gpio:
  motor:
    right: [17, 26] # in3, in4
    left: [25, 16] # in1, in2
    calibration:
      right: 1
      left: 1
```
Esse arquivo define:
- ``camera``
    - **resolution**: tamanho da imagem (`h` e `w`; padrão 640x640)
    - **vertical_flip** / **horizontal_flip**: inverte a imagem, se a câmera estiver montada de outro jeito
    - **brigh**, **contrast**, **saturation**: ajustes de imagem, aplicados depois de abrir a câmera
- ``gpio.motor``
    - **right**: pinos de sinal do motor direito 
    - **left**: pinos de sinal do motor esquerdo
    - **calibration**: fator de velocidade de cada lado, aplicado em todos os movimentos

O ``fps`` não é usado pelo exemplo.

# Dependências 
Principais dependências utilizadas:
- Python
- openCV
- numpy

Além disso o projeto depende da biblioteca do projeto:
```bash
roverlib
```
que fornece:
- interface de câmera
- processamento de imagem
- Controle dos motores
- módulos de visão computacional

# Como usar 
Dentro da pasta do exemplo:

```bash
cd examples/roverKeypadControl
python main.py
```

Ou, a partir da raiz do repositório:

```bash
python -m examples.roverKeypadControl.main
```


# Manipulção do Rover por meio do teclado
Teclas de aceitas:

- Tecla `w`: Move para frente.
- Tecla `s`: Move para trás.
- Tecla `a`: Gira para a esquerda.
- Tecla `d`: Gira para a direita.
- Tecla `e`: Aumenta a velocidade em 10 (máximo 100).
- Tecla `r`: Reduz a velocidade em 10 (mínimo 0).
- Tecla `q`: Usada para sair do programa.

A velocidade inicial é 50. Sem tecla pressionada, o Rover para.