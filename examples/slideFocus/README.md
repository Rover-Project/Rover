# SlideFocus
Sistema de ajuste de forma manual utilizando o teclado.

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
    h: 4656
    w: 3496
  brigh: 0 # Brilho
  contrast: 1 # Contraste 
  saturation: 1 # Saturação
```
Esse arquivo define:
- resolução da câmera
- taxa de frames
- brilho
- contraste
- saturação

# Dependências 
Principais dependências utilizadas:
- Python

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
