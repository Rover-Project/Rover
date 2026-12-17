# LidarAvoidance: Prevenção de Colisão e Navegação Lidar

Este exemplo demonstra como utilizar o sensor Lidar TF-Luna integrado com a biblioteca `roverlib` para construir um sistema autônomo de prevenção de colisões. O Rover monitora obstáculos e utiliza um sistema de decisão baseado em estados e controle PID para desviar de barreiras físicas.

**Só roda na Raspberry Pi**: usa o Lidar real na porta serial `/dev/ttyAMA0` e os motores do Rover. Não há simulação; no PC o programa não inicia.

## Arquitetura e Estrutura de Diretórios

```text
lidarAvoidance/
│
├── config.yaml
├── main.py
├── README.md
└── src/
    ├── __init__.py
    └── avoider.py
```

## Como funciona

O Rover anda para a frente e decide a cada leitura do Lidar (distância em cm):

| Distância | Ação |
|---|---|
| maior que 100 cm | Caminho livre: segue em frente |
| entre 30 e 100 cm | Possível obstáculo: ajusta a velocidade das rodas com o PID e faz uma curva |
| até 30 cm | Obstáculo à frente: para, dá ré, gira para a direita e mede; se não estiver livre, gira para a esquerda e mede de novo |

Se as últimas leituras ficam iguais (o Rover parece preso) ou nenhum lado está livre, ele entra no modo "sem saída" e tenta virar para outra direção. Os giros são por tempo, com as durações testadas no Rover.

Os limites (30 e 100 cm), as velocidades e os ganhos estão fixos no código (`src/avoider.py`).

## config.yaml

```yaml
camera:
  fps: 30
  brigh: 0.25
  saturation: 1
  contrast: 1

lidar:
  port: /dev/ttyAMA0 # UART da Raspberry Pi 5 (ative a porta serial no raspi-config)
  baudrate: 115200

gpio:
  motor:
    right: [17, 26] # in3, in4
    left: [25, 16] # in1, in2
    calibration:
      right: 1
      left: 1
```

- `gpio.motor`: pinos e calibração dos motores.
- `lidar`: porta serial e velocidade do Lidar (padrão `/dev/ttyAMA0` a 115200 baud).
- `camera`: só é usada no modo `"both"` (ver abaixo).

O `main.py` cria o `ObstacleAvoider` com `avoid_type="only"` (só o Lidar). Com `avoid_type="both"`, também abre a câmera da Raspberry Pi e mostra a imagem numa janela, com a distância medida pelo Lidar (`q` na janela encerra). A decisão de desvio continua usando só o Lidar.

## Dependências

- `roverlib` (inclui `pyserial`)
- Raspberry Pi com a serial `/dev/ttyAMA0` habilitada e o Lidar TF-Luna conectado

## Como executar

Dentro da pasta do exemplo:

```bash
cd examples/lidarAvoidance
python main.py
```

Ou, a partir da raiz do repositório:

```bash
python -m examples.lidarAvoidance.main
```
