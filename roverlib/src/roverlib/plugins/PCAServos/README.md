# Plugin PCAServos

Controle de servos ligados a um **PCA9685** (16 canais de PWM via I²C), usando as bibliotecas oficiais da Adafruit. No Rover, ele move os servos da câmera (pan-tilt).

> Em programas, prefira o [`PanTilt`](../../modules/pan_tilt/pan_tilt.py) (`rover.pan_tilt`), que usa este plugin e acrescenta limites de ângulo, *trim*, inversão de sentido e simulação no PC.

## Estrutura

```
PCAServos/
├── __init__.py        # API pública
├── exceptions.py      # PCANotAvailable, ServoAngleError
├── pca9685/
│   ├── __init__.py    # caminho antigo (roverlib.plugins.PCAServos.pca9685), ainda válido
│   ├── servos.py      # PCAServos, Servo (180°), ContinuousServo (360°)
│   └── virtual.py     # VirtualServo, VirtualContinuousServo (simulação)
├── examples/          # scripts para testar o hardware (Raspberry Pi)
│   ├── teste_conexao.py               # comunicação I²C, sem mover os servos
│   ├── camera_pantilt.py              # move o PAN e o TILT da câmera
│   ├── servo_key_control.py           # move os servos pelo teclado (usa este plugin)
│   └── servo_key_control_adafruit.py  # o mesmo, direto com as bibliotecas da Adafruit
└── tests/
```

## Dependências

- `adafruit-blinka`, `adafruit-circuitpython-pca9685` e `adafruit-circuitpython-motor`: já são instaladas junto com a RoverLib.
- I²C ativado na Raspberry Pi (veja [Ligação](#ligação)).
- `i2c-tools`, só para conferir a placa com `i2cdetect` (`sudo apt install i2c-tools`).

## Hardware

| Item | Valor no Rover |
|---|---|
| Controlador | PCA9685, endereço I²C `0x40`, barramento 1 |
| Frequência | 50 Hz (padrão de servos RC) |
| PAN (horizontal) | canal 0, servo de **rotação contínua (360°)** |
| TILT (vertical) | canal 1, servo de **posição (180°)** |

## Ligação

| PCA9685 | Raspberry Pi 5 |
|---|---|
| VCC | 3,3 V (lógica) |
| GND | GND |
| SDA | GPIO 2 (pino 3) |
| SCL | GPIO 3 (pino 5) |
| V+ | fonte externa de 5–6 V para os servos (não alimente servos pela Raspberry Pi) |

Ative o I²C (`sudo raspi-config` → *Interface Options* → *I2C*) e confira a placa:

```bash
i2cdetect -y 1     # deve aparecer "40"
```

## Uso

```python
from roverlib.plugins.PCAServos import PCAServos, Servo, ContinuousServo

with PCAServos(address=0x40) as pca:
    tilt = Servo(pca, channel=1)          # servo de posição
    tilt.angle = 60                       # 0 a 180°; fora disso gera ServoAngleError
    tilt.center()                         # 90°

    pan = ContinuousServo(pca, channel=0) # servo de rotação contínua
    pan.throttle = 0.3                    # velocidade de -1.0 a 1.0
    pan.stop()
```

| Classe | Controle | Métodos e propriedades |
|---|---|---|
| `PCAServos` | placa PCA9685 | `get_servo(channel)`, `close(keep_channels=())` (canais em `keep_channels` seguem com sinal após fechar), uso com `with` |
| `Servo` | ângulo (0–180°) | `angle`, `center()`, `detach()` |
| `ContinuousServo` | velocidade (-1 a 1) | `throttle`, `stop()`, `detach()` |

`detach()` desliga o sinal do servo (sem torque). Depois dele, `Servo.angle` devolve `None` (no `VirtualServo`, continua com o último ângulo).

### Construtores

```python
PCAServos(address=0x40, bus=1, frequency=50)
Servo(pca, channel, min_pulse_us=500, max_pulse_us=2500)
ContinuousServo(pca, channel, min_pulse_us=500, max_pulse_us=2500, neutral_pulse_us=1500)
```

| Parâmetro | Descrição |
|---|---|
| `address` | Endereço I²C da placa. Padrão: `0x40` |
| `bus` | Ignorado: o barramento I²C é escolhido automaticamente (pinos SDA/SCL da Raspberry Pi) |
| `frequency` | Frequência do PWM, em Hz. Padrão: `50` |
| `pca` | A placa (`PCAServos`) em que o servo está ligado |
| `channel` | Canal da placa (0 a 15) |
| `min_pulse_us`, `max_pulse_us` | Pulsos, em microssegundos, de 0° e 180° (`Servo`) ou da velocidade máxima em cada sentido (`ContinuousServo`). Padrão: 500 e 2500 |
| `neutral_pulse_us` | Ignorado: o ponto parado fica no meio entre os pulsos mínimo e máximo. Para corrigir um servo que gira sozinho, use o `pan_trim` do `PanTilt` |

`PCAServos.get_servo(channel, min_pulse=500, max_pulse=2500)` devolve o objeto **da Adafruit** (`adafruit_motor.servo.Servo`), e não o `Servo` da RoverLib: ele não tem `center()` nem a verificação de ângulo. Os pulsos só valem na primeira chamada para cada canal. Normalmente não é preciso chamá-lo: use a classe `Servo`.

## Simulação

Sem I²C (PC), o módulo continua importável e `HARDWARE_AVAILABLE` vale `False`. Criar um `PCAServos` gera `PCANotAvailable`. As classes `VirtualServo` e `VirtualContinuousServo` têm a mesma interface e são usadas automaticamente pelo `PanTilt` fora da Raspberry Pi. Elas não precisam da placa e imprimem no terminal cada mudança:

```python
VirtualServo(channel, name="servo", verbose=True)
VirtualContinuousServo(channel, name="servo 360", verbose=True)
```

`name` aparece nas mensagens, e `verbose=False` as desliga.

## Exceções

| Exceção | Quando | Também é um |
|---|---|---|
| `PCANotAvailable` | bibliotecas/I²C ausentes ou placa não encontrada | `RuntimeError` |
| `ServoAngleError` | ângulo fora de 0–180° | `ValueError` |

Ambas herdam de `RoverLibError`.

## Testes

Na pasta `roverlib/` do repositório:

```bash
python -m pytest src/roverlib/plugins/PCAServos      # PC (sem hardware)
```

Na Raspberry Pi, para testar o hardware (também a partir de `roverlib/`):

```bash
python src/roverlib/plugins/PCAServos/examples/teste_conexao.py    # comunicação I²C, sem mover
python src/roverlib/plugins/PCAServos/examples/camera_pantilt.py   # move o PAN e o TILT
```
