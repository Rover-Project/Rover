"""
pin.py — Camada de abstração Python para controle GPIO (roverlib).

Importa o módulo nativo compilado (_pin_native, compilado na instalação) e expõe uma interface
Pythônica com nomes em português e validações adicionais.

Uso rápido
----------
from roverlib.plugins.pin import Pin, PinMode

led = Pin(17, PinMode.DIGITAL_OUT)
led.on()
led.off()
led.release()

servo = Pin(18, PinMode.PWM)          # hardware PWM
servo.pwm(0.075)                       # ~1,5 ms → posição central (50 Hz)
servo.pwm(0.05, frequency=50)          # explícito
servo.stop_pwm()
servo.release()
"""

from __future__ import annotations


import sys as _sys
import os as _os
from enum import IntEnum as _IntEnum

from .exceptions import PinNotAvailable

# Onde o módulo nativo (_pin_native) pode estar:
#   1. roverlib/plugins/pin/_pin_native*.so -> compilado pelo `pip install` na Raspberry Pi (normal)
#   2. roverlib/plugins/pin/bin/            -> compilado à mão com CMake (ver src/CMakeLists.txt)
_BIN_DIR = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "bin")
if _BIN_DIR not in _sys.path:
    _sys.path.append(_BIN_DIR)

NATIVE_IMPORT_ERROR = None   # motivo da falha ao carregar o módulo nativo (diagnóstico)

try:
    try:
        from . import _pin_native as _native
    except ImportError:
        import _pin_native as _native
    HARDWARE_AVAILABLE = True
    # Re-exporta o enum nativo para que o usuário possa fazer `from roverlib.plugins.pin import PinMode`
    PinMode = _native.PinMode
except ImportError as _error:
    # PC, ou Raspberry Pi em que o módulo não foi compilado.
    # O módulo continua importável; criar um Pin gera PinNotAvailable.
    _native = None
    HARDWARE_AVAILABLE = False
    NATIVE_IMPORT_ERROR = _error

    class PinMode(_IntEnum):
        """
        Modo de operação de um pino: `DIGITAL_IN` (entrada digital), `DIGITAL_OUT`
        (saída digital, também aceita PWM por software) ou `PWM` (PWM por hardware,
        só nos pinos 12, 13, 18 e 19).

        Na Raspberry Pi com o módulo nativo, `PinMode` vem do módulo nativo, com os
        mesmos nomes e valores. Esta versão em Python é usada quando ele não está
        disponível, para que o código continue importável.
        """
        DIGITAL_IN = 0
        DIGITAL_OUT = 1
        PWM = 2


def is_raspberry_pi() -> bool:
    """
    Indica se o código está rodando em uma Raspberry Pi.

    Returns:
        bool: True se `/proc/device-tree/model` identificar uma Raspberry Pi.
    """
    try:
        with open("/proc/device-tree/model", encoding="utf-8", errors="ignore") as f:
            return "raspberry pi" in f.read().lower()
    except OSError:
        return False


def _unavailable_message() -> str:
    """Explica por que a GPIO não está disponível e como resolver."""
    if not is_raspberry_pi():
        return ("O controle de GPIO só funciona na Raspberry Pi. "
                "No computador, use o modo simulação (o Robot e o Rover fazem isso sozinhos).")
    python = f"{_sys.version_info.major}.{_sys.version_info.minor}"
    return (
        f"O módulo nativo do plugin pin não foi compilado para este Python ({python}). "
        "Ele é compilado durante a instalação da RoverLib e precisa de um compilador C++ "
        "e dos cabeçalhos do Python. Para resolver, na pasta do repositório:\n"
        "    sudo apt install build-essential python3-dev\n"
        "    pip install -e roverlib --no-deps --force-reinstall -v\n"
        f"Erro original: {NATIVE_IMPORT_ERROR}"
    )


# Na Raspberry Pi, a falta do módulo nativo é um problema de instalação: avisa logo na importação,
# em vez de deixar o Robot cair na simulação sem explicação.
if not HARDWARE_AVAILABLE and is_raspberry_pi():
    import warnings as _warnings
    _warnings.warn(_unavailable_message(), RuntimeWarning, stacklevel=2)


def gpio_base() -> int:
    """
    Número do pino BCM 0 no sysfs (Pi 5: 571; Pi 4: 512), descoberto pelo módulo nativo.
    Pode ser forçado com a variável de ambiente ROVER_GPIO_BASE.

    Returns:
        int: o número no sysfs que corresponde ao pino BCM 0.

    Raises:
        PinNotAvailable: o módulo nativo não está disponível (PC, ou não compilado).
    """
    if not HARDWARE_AVAILABLE:
        raise PinNotAvailable(_unavailable_message())
    return _native.gpio_base()


class Pin:
    """
    Controla um pino GPIO da Raspberry Pi.

    Só funciona na Raspberry Pi, com o módulo nativo (C++) compilado na instalação.
    Os erros do módulo nativo (pino inválido, modo errado, valor fora da faixa)
    chegam como `RuntimeError`.

    Exemplos:

    Saída digital:

    ```python
    led = Pin(17, PinMode.DIGITAL_OUT)
    led.on()
    led.off()
    led.release()
    ```

    PWM por hardware (servo):

    ```python
    servo = Pin(18, PinMode.PWM)
    servo.pwm(0.075)          # posição central (50 Hz padrão)
    servo.pwm(0.05, 50)       # duty + frequência explícitos
    servo.stop_pwm()
    servo.release()
    ```

    PWM por software (qualquer pino DIGITAL_OUT):

    ```python
    motor = Pin(17, PinMode.DIGITAL_OUT)
    motor.pwm(0.5, 1000)      # 50 % duty, 1 kHz
    motor.stop_pwm()
    motor.release()
    ```
    """

    def __init__(self, number: int, mode: PinMode) -> None:
        """
        Configura o pino no modo pedido.

        Args:
            number (int): número BCM do pino (0 a 27).
            mode (PinMode): `PinMode.DIGITAL_IN`, `PinMode.DIGITAL_OUT` ou `PinMode.PWM`
                (PWM por hardware só nos pinos 12, 13, 18 e 19).

        Raises:
            PinNotAvailable: o módulo nativo não está disponível (PC, ou não compilado).
            RuntimeError: pino fora de 0 a 27, `PinMode.PWM` em um pino sem PWM por
                hardware, ou falha ao acessar a GPIO.
        """
        if not HARDWARE_AVAILABLE:
            raise PinNotAvailable(_unavailable_message())
        self._pin = _native.Pin(number, mode)

    # ------------------------------------------------------------------ #
    #  Interface Digital                                                   #
    # ------------------------------------------------------------------ #

    def on(self) -> None:
        """Coloca o pino em nível alto (HIGH). Requer modo DIGITAL_OUT."""
        self._pin.write(1)

    def off(self) -> None:
        """Coloca o pino em nível baixo (LOW). Requer modo DIGITAL_OUT."""
        self._pin.write(0)

    def write(self, value: int) -> None:
        """
        Escreve um valor digital no pino. Requer modo DIGITAL_OUT.

        Args:
            value (int): `0` (LOW) ou `1` (HIGH).

        Raises:
            RuntimeError: o pino não está no modo DIGITAL_OUT, já foi liberado, ou o valor
                não é 0 nem 1.
        """
        self._pin.write(value)

    def read(self) -> int:
        """
        Lê o valor digital do pino. Requer modo DIGITAL_IN.

        Returns:
            int: `0` ou `1`.

        Raises:
            RuntimeError: o pino não está no modo DIGITAL_IN ou já foi liberado.
        """
        return self._pin.read()

    # ------------------------------------------------------------------ #
    #  Interface PWM                                                       #
    # ------------------------------------------------------------------ #

    def pwm(self, duty: float, frequency: float = 50.0) -> None:
        """
        Configura e inicia o sinal PWM.

        Nos pinos 12, 13, 18 e 19 em modo PWM, usa o PWM por hardware; nos demais
        pinos em modo DIGITAL_OUT, usa PWM por software (em uma thread).

        Args:
            duty (float): ciclo de trabalho, entre `0.0` (0 %) e `1.0` (100 %).
            frequency (float, optional): frequência em Hz. Padrão `50.0`.

        Raises:
            RuntimeError: o pino não está no modo PWM nem DIGITAL_OUT, já foi liberado,
                `duty` está fora de 0.0 a 1.0 ou `frequency` não é maior que zero.

        Exemplos:

        Servo motor (período de 20 ms):

        ```python
        servo.pwm(0.05)    # 1 ms  → posição mínima
        servo.pwm(0.075)   # 1,5 ms → posição central
        servo.pwm(0.10)    # 2 ms  → posição máxima
        ```

        ESC / motor DC:

        ```python
        motor.pwm(0.0)     # parado
        motor.pwm(0.5)     # 50 % de potência
        motor.pwm(1.0)     # potência máxima
        ```
        """
        self._pin.pwmWrite(duty, frequency)

    def stop_pwm(self) -> None:
        """Para o sinal PWM sem liberar o pino."""
        self._pin.pwmStop()

    # ------------------------------------------------------------------ #
    #  Liberação                                                           #
    # ------------------------------------------------------------------ #

    def release(self) -> None:
        """Libera o pino do sysfs e encerra quaisquer threads ativas."""
        self._pin.release()

    # ------------------------------------------------------------------ #
    #  Propriedades informativas                                           #
    # ------------------------------------------------------------------ #

    @property
    def duty(self) -> float:
        """Duty cycle atual (0.0–1.0)."""
        return self._pin.getDuty()

    @property
    def frequency(self) -> float:
        """Frequência PWM atual em Hz."""
        return self._pin.getFrequency()

    @property
    def mode(self) -> PinMode:
        """Modo de operação configurado."""
        return self._pin.getMode()

    @property
    def number(self) -> int:
        """Número BCM do pino."""
        return self._pin.getPinNumber()

    @property
    def active(self) -> bool:
        """``True`` se o pino está inicializado e não foi liberado."""
        return self._pin.isActive()

    # ------------------------------------------------------------------ #
    #  Context manager (with statement)                                    #
    # ------------------------------------------------------------------ #

    def __enter__(self) -> "Pin":
        return self

    def __exit__(self, *_) -> None:
        self.release()

    # ------------------------------------------------------------------ #
    #  Representação                                                       #
    # ------------------------------------------------------------------ #

    def __repr__(self) -> str:
        return repr(self._pin)
