# Motor

Driver de baixo nível para controle de motores DC via Ponte-H L298N, com suporte a modo virtual para simulação e testes sem hardware.

---

## Sumário
 
- [Visão Geral](#visão-geral)
- [Estrutura do Plugin](#estrutura-do-plugin)
- [Instalação e Requisitos](#instalação-e-requisitos)
- [Ligação](#ligação)
- [Uso Rápido](#uso-rápido)
- [Referência da API](#referência-da-api)
  - [MotorInterface](#motorinterface)
  - [MotorDriver](#motordriver)
  - [VirtualMotor](#virtualmotor)
  - [Exceções](#exceções)
- [Diagrama de Classes](#diagrama-de-classes)
- [Direções de Rotação](#direções-de-rotação)
- [Exemplos](#exemplos)
- [Simulação](#simulação)
- [Testes](#testes)
---

## Visão Geral

O plugin motor fornece uma abstração para controle de motores DC conectados a uma **Ponte-H L298N** em uma Raspberry Pi. Ele é composto por:

| Classe | Descrição |
|---|---|
| `MotorInterface` | Contrato abstrato (ABC) que define o comportamento esperado de qualquer driver de motor |
| `MotorDriver` | Implementação real que usa o plugin `pin` (C++/pybind11) para controlar os pinos GPIO |
| `VirtualMotor` | Implementação de simulação — permite desenvolver e testar lógica sem hardware físico |

---

## Estrutura do Plugin

```
motor/
├── __init__.py         # API pública
├── motorInterface.py   # Classe base abstrata
├── motorDriver.py      # Driver real (requer Raspberry Pi + plugin pin)
├── virtual.py          # Driver de simulação (VirtualMotor)
├── vitualMotor.py      # Nome antigo de virtual.py, mantido por compatibilidade
├── exceptions.py       # Exceções do plugin
└── tests/
```

---

## Instalação e Requisitos

### Modo Virtual (simulação)

Não exige dependências externas. Funciona em qualquer sistema com Python 3.9+.

```python
from roverlib.plugins.motor import VirtualMotor
```

### Modo Real (Raspberry Pi)

Requer:
- Raspberry Pi com GPIO disponível
- Plugin `pin` compilado (`roverlib.plugins.pin`)

```python
from roverlib.plugins.motor import MotorDriver
```

> ⚠️ Se o plugin `pin` não estiver disponível, `HARDWARE_AVAILABLE` vale `False` e criar um `MotorDriver` levanta `MotorCreationError` (que também é um `ImportError`).

---

## Ligação

Cada motor usa duas entradas da L298N. No Rover (numeração BCM):

| Motor | Entradas da L298N | Pinos (`pins`) |
|---|---|---|
| Direito | IN3 / IN4 | `(17, 26)` |
| Esquerdo | IN1 / IN2 | `(25, 16)` |

O primeiro pino da tupla recebe o PWM em `"FORWARD"` e o segundo em `"BACKWARD"`. Se uma roda girar ao contrário, troque a ordem dos pinos (ou os fios do motor). Esses pinos ficam na seção `motors` do `config.yaml`.

---

## Uso Rápido

```python
from roverlib.plugins.motor import VirtualMotor

# Instancia o motor com os pinos GPIO e uma tag identificadora
motor = VirtualMotor(pins=(25, 16), tag="motor_esquerdo")

# Inicializa os recursos
motor.initialize()

# Move para frente a 75% de velocidade
motor.set_movement(speed=75, direction="FORWARD")

# Move para trás a 50%
motor.set_movement(speed=50, direction="BACKWARD")

# Para o motor
motor.stop()

# Libera os recursos ao fim do uso
motor.cleanup()
```

---

## Referência da API

### `MotorInterface`

> `motorInterface.py`

Classe base abstrata (ABC). Define o contrato que todo driver de motor deve seguir.

Todos os métodos abaixo são abstratos e devem ser implementados pelas subclasses.

---

#### `__init__(pins, pwm_frequency=1000)`

| Parâmetro       | Tipo              | Descrição                                              |
|-----------------|-------------------|--------------------------------------------------------|
| `pins`          | `tuple[int, int]` | Pinos GPIO conectados às entradas IN1 e IN2 da Ponte-H |
| `pwm_frequency` | `int`             | Frequência do sinal PWM em Hz (padrão: `1000`)         |

---

#### `initialize()`

Configura os pinos GPIO e inicia os sinais PWM. Deve ser chamado antes de qualquer operação de movimento.

---

#### `set_movement(speed, direction="FORWARD")`

Controla a velocidade e direção de rotação do motor.

| Parâmetro | Tipo | Descrição |
|---|---|---|
| `speed` | `float` | Velocidade de rotação de `0.0` a `100.0` (%) |
| `direction` | `str` | Direção: `"FORWARD"`, `"BACKWARD"` ou `"STOP"` |

**Exceções:**
- `UninitializedMotorError` — motor não foi inicializado.
- `DirectionInvalidMotorError` — direção de rotação inválida.

---

#### `stop()`

Para imediatamente a rotação do motor (atalho para `set_movement(0, "STOP")`).

---

#### `cleanup()`

Para o motor e libera os recursos GPIO alocados.

---

### `MotorDriver`

> `motorDriver.py`

Implementação real do `MotorInterface` utilizando o plugin `pin` (C++/pybind11).

**Parâmetros adicionais no `__init__`:**

Mesmos parâmetros da interface. Lança `MotorCreationError` se o plugin `pin` não estiver disponível.

`initialize()` e `cleanup()` podem ser chamados mais de uma vez sem erro, e imprimem uma linha no terminal (`MotorDriver inicializado. Pinos: (17, 26)  Frequência PWM: 1000 Hz` e `MotorDriver: recursos liberados.`).

**Atributos internos:**

| Atributo | Tipo | Descrição |
|---|---|---|
| `_pin1` | `Pin \| None` | Objeto Pin para IN1 |
| `_pin2` | `Pin \| None` | Objeto Pin para IN2 |
| `_initialized` | `bool` | Flag de estado de inicialização |

**Comportamento de `cleanup()`:**  
Além de parar o motor, chama `release()` em ambos os pinos e os define como `None`.

---

### `VirtualMotor`

> `virtual.py`

Implementação de simulação do `MotorInterface`. Não interage com hardware real — apenas imprime as ações no terminal. Ideal para testes e desenvolvimento.

**Assinatura:** `VirtualMotor(pins, tag="motor", pwm_frequency=1000, verbose=True)`

**Parâmetros adicionais no `__init__`:**

| Parâmetro | Tipo | Descrição |
|---|---|---|
| `tag` | `str` | Nome/identificador do motor (usado nos logs). Padrão: `"motor"` |
| `verbose` | `bool` | Se `True` (padrão), imprime no terminal quando o movimento muda |

**Atributos de estado:**

| Atributo | Tipo | Descrição |
|---|---|---|
| `speed` | `float` | Velocidade atual, de `0` a `100` (vale `0` em `"STOP"`) |
| `direction` | `str` | Direção atual: `"FORWARD"`, `"BACKWARD"` ou `"STOP"` (sempre em maiúsculas). Começa em `"STOP"` |

**Exemplo de saída no terminal** (o código do [Uso Rápido](#uso-rápido)):

```
[simulação] Motor motor_esquerdo inicializado. Pinos: (25, 16)  Frequência PWM: 1000Hz
[simulação] motor_esquerdo: Frente - velocidade: 75
[simulação] motor_esquerdo: Trás - velocidade: 50
[simulação] motor_esquerdo: Parado - velocidade: 0
[simulação] Motor motor_esquerdo: recursos liberados.
```

---

### Exceções

> `exceptions.py`

| Exceção | Herda de | Quando é levantada |
|---|---|---|
| `UninitializedMotorError` | `RoverLibError`, `RuntimeError` | Ao chamar `set_movement()` ou `stop()` antes de `initialize()` |
| `DirectionInvalidMotorError` | `RoverLibError`, `ValueError` | Ao passar uma direção inválida para `set_movement()` |
| `MotorCreationError` | `HardwareNotAvailable`, `ImportError` | Ao criar um `MotorDriver` sem GPIO (plugin `pin` indisponível) |

---

## Diagrama de Classes

```
MotorInterface (ABC)
│
├── MotorDriver          ← Raspberry Pi (plugin pin)
│
└── VirtualMotor         ← Simulação / Testes
```

---

## Direções de Rotação

| Valor | Efeito |
|---|---|
| `"FORWARD"` | Rotação para frente |
| `"BACKWARD"` | Rotação para trás |
| `"STOP"` | Para o motor (duty cycle 0 em ambos os pinos) |

> A comparação de direção é **case-insensitive**: `"forward"`, `"Forward"` e `"FORWARD"` são equivalentes.

A velocidade é sempre **normalizada** para o intervalo `[0.0, 100.0]`, utilizando `min(abs(speed), 100.0)`.

---

## Exemplos

### Usando `MotorDriver`

```python
from roverlib.plugins.motor import MotorDriver

motor = MotorDriver(pins=(17, 26), pwm_frequency=1000)   # motor direito do Rover
motor.initialize()

motor.set_movement(speed=60, direction="FORWARD")

motor.cleanup()
```

### Tratamento de Exceções

```python
from roverlib.plugins.motor import VirtualMotor
from roverlib.plugins.motor import UninitializedMotorError, DirectionInvalidMotorError

motor = VirtualMotor(pins=(25, 16), tag="motor_teste")

try:
    motor.set_movement(50)  # Erro: não inicializado
except UninitializedMotorError as e:
    print(f"Erro: {e}")

motor.initialize()

try:
    motor.set_movement(50, direction="ESQUERDA")  # Erro: direção inválida
except DirectionInvalidMotorError as e:
    print(f"Erro: {e}")
```

Saída:

```
Erro: Motor não inicializado. Chame initialize() primeiro.
[simulação] Motor motor_teste inicializado. Pinos: (25, 16)  Frequência PWM: 1000Hz
Erro: Direção de rotação para o motor inválida. A direção só pode ser: ['forward', 'backward', stop']
```

### Dois motores em paralelo

```python
from roverlib.plugins.motor import VirtualMotor

left  = VirtualMotor(pins=(25, 16), tag="esquerdo")
right = VirtualMotor(pins=(17, 26), tag="direito")

for motor in (left, right):
    motor.initialize()

# Avançar
left.set_movement(80, "FORWARD")
right.set_movement(80, "FORWARD")

# Curva à direita (reduz motor direito)
left.set_movement(80, "FORWARD")
right.set_movement(30, "FORWARD")

# Parar
left.stop()
right.stop()

for motor in (left, right):
    motor.cleanup()
```

---

## Simulação

O `VirtualMotor` tem a mesma interface do `MotorDriver`: imprime os comandos no terminal (só quando o movimento muda) e guarda o estado em `speed` e `direction`. O `Robot` (`rover.move`) o usa automaticamente quando `HARDWARE_AVAILABLE` é `False`, com `simulate=True` ou com `ROVER_SIMULATE=1` (a variável só vale quando `simulate` é automático).

---

## Testes

Na pasta `roverlib/` do repositório:

```bash
python -m pytest src/roverlib/plugins/motor
```

Os testes rodam no PC, sem hardware. O `MotorDriver` é testado com um `Pin` falso, conferindo o PWM aplicado em cada entrada da ponte-H.
