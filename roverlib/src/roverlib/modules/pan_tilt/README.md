# Módulo Pan-Tilt

Controle de alto nível do suporte pan-tilt da câmera do Rover. Usa os servos do plugin [`PCAServos`](../../plugins/PCAServos/) (PCA9685, I²C) e, fora da Raspberry Pi, servos simulados.

- **PAN** (horizontal): servo de **rotação contínua (360°)**, controlado por velocidade e tempo. Como o servo não informa a sua posição, o `PanTilt` a **estima** (velocidade × tempo) para respeitar os limites do giro (o cabo flat da câmera não pode ser forçado) e voltar a câmera para a frente.
- **TILT** (vertical): servo de **posição (180°)**, controlado por ângulo.

## Estrutura

```
pan_tilt/
├── __init__.py
├── pan_tilt.py      # PanTilt
└── tests/           # testes (rodam sem hardware, em modo simulação)
```

## Uso

Pela classe `Rover` (recomendado), o `PanTilt` é `rover.pan_tilt`, configurado pela seção `pan_tilt:` do `config.yaml`:

```python
from roverlib import Rover

with Rover.from_config("config.yaml") as rover:
    rover.pan_tilt.tilt_to(60)
```

Ou diretamente:

```python
from roverlib import PanTilt
# ou: from roverlib.modules.pan_tilt.pan_tilt import PanTilt

with PanTilt() as camera_mount:
    camera_mount.tilt_to(60)                 # inclina para 60°
    camera_mount.pan_to(30)                  # gira até ~30° à direita
    camera_mount.pan_left(20, duration=0.3)  # gira para a esquerda por 0,3 s
    camera_mount.center()                    # volta a olhar para a frente
```

**Posição do PAN:** 0° é a câmera olhando para a frente do Rover; positivo é a direita. O programa deve **começar com a câmera de frente** (o `cleanup()` a deixa assim ao terminar). Se a estimativa se perder, alinhe a câmera e chame `reset_pan_position(0)`.

### Construtor

```python
PanTilt(
    pan_channel=0, tilt_channel=1, address=0x40,
    tilt_min=0, tilt_max=180, tilt_center=90, tilt_invert=False,
    pan_trim=0.0, pan_invert=False, pan_min=-50, pan_max=50,
    pan_degrees_per_second=125, pan_calibration_speed=20,
    pan_pulse=(500, 2500), tilt_pulse=(500, 2500),
    hold_tilt=True, simulate=None,
)
```

| Parâmetro | Chave no `config.yaml` | Descrição |
|---|---|---|
| `pan_channel`, `tilt_channel` | `pan.channel`, `tilt.channel` | Canais do PCA9685. Padrão: `0` e `1` |
| `address` | `address` | Endereço I²C do PCA9685. Padrão: `0x40` |
| `tilt_min`, `tilt_max` | `tilt.min`, `tilt.max` | Limites do TILT, em graus (protegem o suporte). Padrão: `0` e `180` |
| `tilt_center` | `tilt.center` | Ângulo do TILT com a câmera olhando para a frente. Padrão: `90` |
| `tilt_invert` | `tilt.invert` | Inverte o sentido do TILT, se `tilt_up()` abaixar a câmera |
| `pan_trim` | `pan.trim` | Sinal (**de -1.0 a 1.0**) em que o servo PAN fica realmente parado. Ajuste se a câmera girar sozinha devagar após `stop_pan()`; `0.01` já é um ajuste pequeno |
| `pan_invert` | `pan.invert` | Inverte o sentido do PAN, se `pan_right()` girar para a esquerda |
| `pan_min`, `pan_max` | `pan.min`, `pan.max` | Limites do giro, em graus (`pan_min` ≤ 0 ≤ `pan_max`). Padrão: `-50` e `50`. `None` (no YAML, `null`) tira o limite |
| `pan_degrees_per_second` | `pan.degrees_per_second` | Graus por segundo que o PAN gira na velocidade `pan_calibration_speed`. Um número vale para os dois sentidos; um par `(direita, esquerda)` corrige servos mais rápidos em um sentido. Padrão: `125` |
| `pan_calibration_speed` | `pan.calibration_speed` | Velocidade (0 a 100) usada na medição acima. Também é a velocidade padrão de `pan_to()`. Padrão: `20` |
| `pan_pulse`, `tilt_pulse` | `pan.pulse`, `tilt.pulse` | Pulsos mínimo e máximo de cada servo, em microssegundos. Padrão: `(500, 2500)` |
| `hold_tilt` | `tilt.hold` | Se `True` (padrão), o TILT continua segurando a câmera no centro depois do `cleanup()`. Sem sinal, o peso da câmera a faria cair |
| `simulate` | `simulate` | `None` (padrão; `auto` no YAML): usa o PCA9685 se disponível, senão simula. `True`: sempre simula. `False`: exige o hardware |

**Medir `pan_degrees_per_second`:** é o que torna a posição estimada confiável. Gire o PAN na velocidade `pan_calibration_speed` por um tempo conhecido e meça o ângulo, nos dois sentidos. Com os limites ativos, o giro para no limite **estimado**; para medir, use `pan_min=None, pan_max=None` ou o script `plugins/PCAServos/examples/camera_pantilt.py`.

### PAN (horizontal)

| Método | Descrição |
|---|---|
| `pan(speed, duration=None)` | Gira com velocidade de **-100 a 100** (positivo: direita; `0` para). Com `duration`, **bloqueia** até o fim do giro; sem `duration`, retorna na hora e o giro continua até `stop_pan()`, outro comando ou o limite |
| `pan_right(speed=30, duration=None)` | O mesmo que `pan(abs(speed), duration)` |
| `pan_left(speed=30, duration=None)` | O mesmo que `pan(-abs(speed), duration)` |
| `pan_to(angle, speed=None)` | Gira até o ângulo estimado (limitado a `[pan_min, pan_max]`) e devolve o ângulo de destino. **Bloqueia** até o fim do giro. Velocidade padrão: `pan_calibration_speed` |
| `pan_degrees(degrees, speed=None)` | Gira `degrees` a partir da posição atual (positivo: direita), usando `pan_to()`. **Bloqueia**. Devolve o ângulo de destino |
| `stop_pan()` | Para o giro |
| `reset_pan_position(angle=0.0)` | Informa a posição real do PAN, corrigindo a estimativa (use com a câmera parada) |
| `pan_position` | Propriedade: ângulo estimado do PAN |
| `pan_speed` | Propriedade: velocidade atual do PAN (-100 a 100) |

O giro sempre para sozinho ao chegar em `pan_min` ou `pan_max`.

### TILT (vertical)

| Método | Descrição |
|---|---|
| `tilt_to(angle, smooth=False, step=2, delay=0.02)` | Inclina para o ângulo (limitado a `[tilt_min, tilt_max]`) e devolve o ângulo aplicado. Com `smooth=True`, move em passos de `step` graus com pausas de `delay` segundos, bloqueando o programa |
| `tilt_up(step=10, smooth=False)` | Sobe `step` graus a partir do ângulo atual. Devolve o ângulo aplicado |
| `tilt_down(step=10, smooth=False)` | Desce `step` graus a partir do ângulo atual. Devolve o ângulo aplicado |
| `tilt_angle` | Propriedade: ângulo atual do TILT (`tilt_center` se ainda não foi movido) |

### Geral

| Método | Descrição |
|---|---|
| `center(smooth=False)` | PAN em 0° (estimado) e TILT em `tilt_center`. **Bloqueia** enquanto o PAN gira |
| `stop()` | Para o PAN (o TILT mantém a posição) |
| `cleanup()` | Centraliza a câmera e desliga os sinais (o TILT continua com sinal se `hold_tilt=True`). Chamado automaticamente pelo `with`; pode ser chamado mais de uma vez |
| `simulated` | Atributo: `True` se os servos são simulados |

> **Escalas diferentes:** a velocidade de `pan()` vai de -100 a 100, enquanto `pan_trim` vai de -1.0 a 1.0.

## Simulação

Sem I²C (PC), o `PanTilt` usa `VirtualContinuousServo` (PAN) e `VirtualServo` (TILT), que imprimem cada mudança no terminal. Ao criar o `PanTilt` no PC, aparece o aviso:

```
AVISO: hardware de servos não disponível. Usando servos simulados. Use PanTilt(..., simulate=False) para exigir o hardware.
```

O exemplo do [Uso](#uso) gera, em modo simulação:

```
[simulação] TILT (canal 1): 60°
[simulação] PAN (canal 0): velocidade +0.20
[simulação] PAN (canal 0): velocidade +0.00
...
```

A simulação também pode ser forçada com `simulate=True` (`simulate: true` na seção `pan_tilt:`) ou com `ROVER_SIMULATE=1`, que só vale quando `simulate` é automático.

## Exceções

| Exceção | Quando | Também é um |
|---|---|---|
| `ValueError` | ângulos do TILT fora de `0 <= tilt_min <= tilt_center <= tilt_max <= 180`; limites do PAN fora de `pan_min <= 0 <= pan_max`; `pan_degrees_per_second` ou `pan_calibration_speed` menores ou iguais a zero | — |
| `PCANotAvailable` | o hardware é usado (não simulado), mas o PCA9685 não pôde ser acessado pelo I²C (por exemplo, `simulate=False` no PC) | `HardwareNotAvailable`, `RoverLibError`, `RuntimeError` |

Os ângulos fora dos limites não geram erro: são limitados ao intervalo permitido.

## Testes

Na pasta `roverlib/` do repositório:

```bash
python -m pytest src/roverlib/modules/pan_tilt/tests
```

Os testes rodam no PC, em modo simulação.
