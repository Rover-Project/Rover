# MediaPiper: Reconhecimento de Gestos

Reconhece gestos da mão em tempo real com o **MediaPipe** (`GestureRecognizer`), usando os frames da câmera lidos do `rpicam-vid`. Na janela da imagem aparecem o gesto reconhecido, com a confiança, e os pontos da mão. O reconhecimento usa a API `mediapipe.tasks`, e os pontos são desenhados com o OpenCV, sem a API antiga `mp.solutions` (que não existe nas versões recentes do MediaPipe).

Este exemplo **não usa a RoverLib**: lê a câmera diretamente pelo `rpicam-vid` (vídeo YUV420, 640x480 a 30 fps) e não move o Rover.

**Só roda na Raspberry Pi**, com a câmera da Raspberry Pi e o `rpicam-vid` instalado.

## Estrutura

```bash
mediaPiper/
│
├── gesture_recognizer.task   # modelo do MediaPipe
├── testMediaPipe.py
└── README.md
```

## Dependências

- `rpicam-apps` (fornece o `rpicam-vid`; já vem no Raspberry Pi OS)
- OpenCV e NumPy
- MediaPipe: instale com o extra `[ai]` da roverlib, a partir do repositório clonado (a biblioteca ainda não está no PyPI, e `pip install roverlib` instala outro pacote):

```bash
pip install "./Rover/roverlib[ai]"
```

Ou instale só o MediaPipe: `pip install mediapipe`.

## Como executar

O script carrega o `gesture_recognizer.task` do diretório atual, então execute **dentro da pasta do exemplo**:

```bash
cd examples/mediaPiper
python testMediaPipe.py
```

Na janela da imagem, `q` encerra.
