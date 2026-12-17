# GPIO (plugin pin)

Controle de baixo nível dos pinos GPIO e do PWM da Raspberry Pi. O `Robot` (motores) usa este plugin por dentro; use-o diretamente só para ligar outros componentes, como LEDs, botões ou servos ligados direto à GPIO.

```python
from roverlib.plugins.pin import Pin, PinMode

with Pin(17, PinMode.DIGITAL_OUT) as led:
    led.on()
```

O trabalho é feito por um módulo nativo em C++ (`_pin_native`), compilado durante o `pip install` na Raspberry Pi. A classe `Pin` em Python repassa os comandos para ele. No PC, ou na Raspberry Pi sem o módulo compilado, o plugin continua importável, mas criar um `Pin` ou chamar `gpio_base()` gera `PinNotAvailable`. Os erros do módulo nativo (pino inválido, modo errado, valor fora da faixa) chegam como `RuntimeError`.

Mais detalhes sobre a compilação e exemplos no [README do plugin pin](https://github.com/Rover-Project/Rover/tree/main/roverlib/src/roverlib/plugins/pin).

## Disponibilidade

| Nome | Tipo | Descrição |
|---|---|---|
| `HARDWARE_AVAILABLE` | `bool` | `True` se o módulo nativo foi carregado (Raspberry Pi com o módulo compilado). |
| `NATIVE_IMPORT_ERROR` | `ImportError` ou `None` | Motivo da falha ao carregar o módulo nativo, para diagnóstico. |
| `is_raspberry_pi()` | função | Indica se o código está rodando em uma Raspberry Pi. |
| `gpio_base()` | função | Número do pino BCM 0 no sysfs (Pi 5: 571; Pi 4: 512). |

```python
from roverlib.plugins.pin import HARDWARE_AVAILABLE, NATIVE_IMPORT_ERROR

if not HARDWARE_AVAILABLE:
    print("GPIO indisponível:", NATIVE_IMPORT_ERROR)
```

## PinMode

| Valor | Uso |
|---|---|
| `PinMode.DIGITAL_IN` | Entrada digital: `read()`. |
| `PinMode.DIGITAL_OUT` | Saída digital: `on()`, `off()`, `write()`; também aceita `pwm()` (PWM por software). |
| `PinMode.PWM` | PWM por hardware: `pwm()`. Só nos pinos 12, 13, 18 e 19. |

Na Raspberry Pi, `PinMode` vem do módulo nativo; sem ele, é usada uma versão em Python com os mesmos nomes e valores, documentada abaixo.

::: roverlib.plugins.pin.pin.PinMode

## Pin

::: roverlib.plugins.pin.pin.Pin

## Funções

::: roverlib.plugins.pin.pin.gpio_base

::: roverlib.plugins.pin.pin.is_raspberry_pi

## Exceção

::: roverlib.plugins.pin.exceptions.PinNotAvailable
