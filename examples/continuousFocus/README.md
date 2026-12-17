# ContinuousFocus: AutoFoco e Captura de Imagem

Este exemplo demonstra a utilização básica do módulo de câmera da `roverlib` com o foco contínuo ativado (Auto-Focus). Ele inicializa a transmissão de vídeo e permite a captura de imagens de alta resolução sob demanda.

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
