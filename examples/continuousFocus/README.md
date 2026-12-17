# ContinuousFocus: AutoFoco e Captura de Imagem

Este exemplo demonstra a utilização básica do módulo de câmera da `roverlib` com o foco contínuo ativado (Auto-Focus). Ele inicializa a transmissão de vídeo e permite salvar uma foto (na resolução do `config.yaml`, 1280x720) sob demanda.

**Só roda na Raspberry Pi**: exige a câmera com autofoco (`AfCamera`, Picamera2). Não há fallback para webcam; no PC, o programa avisa que a câmera não pôde ser iniciada e encerra.

## Arquitetura e Estrutura de Diretórios

```text
continuousFocus/
│
├── config.yaml
├── main.py
├── README.md
└── src/
    ├── __init__.py
    └── focus_app.py
```

## config.yaml

```yaml
camera:
  resolution:
    h: 720
    w: 1280
  vertical_flip: false    # true se a imagem aparecer de cabeça para baixo
  horizontal_flip: false  # true se a imagem aparecer espelhada
  brigh: 0.25
  contrast: 1
  saturation: 1
```

## Teclas

Na janela da imagem:
- `s`: salva o frame atual como `foto.jpeg` (no diretório de onde o programa foi executado) e **encerra** o programa;
- `q`: encerra sem salvar.

## Dependências

- `roverlib` (com OpenCV)
- Picamera2 e libcamera (já vêm no Raspberry Pi OS)

## Como executar

Dentro da pasta do exemplo:

```bash
cd examples/continuousFocus
python main.py
```

Ou, a partir da raiz do repositório:

```bash
python -m examples.continuousFocus.main
```
