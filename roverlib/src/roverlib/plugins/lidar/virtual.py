"""
Lidar simulado, com a mesma interface de Lidar.
Usado pelo Rover fora da Raspberry Pi (ou quando a simulação é pedida).
"""

# Mesmos critérios do Lidar real
_MIN_STRENGTH = 100
_SATURATED_STRENGTH = 65535


class VirtualLidar:
    """
    Simula o Lidar TF-Luna. A distância "medida" é a que você definir:

        lidar = VirtualLidar(distance=200)
        lidar.start()
        lidar.is_obstacle(30)     # False
        lidar.set_distance(20)    # simula um obstáculo a 20 cm
        lidar.is_obstacle(30)     # True

    Como no `Lidar` real, antes do primeiro `start()` não há leitura: `get_read()` devolve
    (-1, -1, -1), `get_distance()` devolve None e `is_obstacle()` devolve False. Depois de
    `stop()`, as funções continuam devolvendo a última leitura. A única diferença é que a
    leitura simulada está disponível logo após `start()`, sem esperar o primeiro quadro.
    """

    def __init__(self, distance: float = 200, strength: int = 1000, temperature: float = 30.0,
                 verbose: bool = True, **_serial_options):
        """
        Args:
            distance: distância simulada, em cm (padrão 200 cm: caminho livre).
            strength: força do sinal simulada (abaixo de 100 a leitura é considerada inválida).
            temperature: temperatura simulada do chip, em °C.
            verbose: se True, imprime quando a distância simulada muda.
            **_serial_options: opções do Lidar real (port, baudrate...), aceitas e ignoradas.
        """
        self.verbose = verbose
        self._running = False
        self._started = False # como no Lidar real, só há leitura depois do primeiro start()
        self._read = (int(distance), int(strength), float(temperature))

    def _log(self, msg):
        if self.verbose:
            print(msg)

    def __enter__(self):
        self.start()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.stop()
        return False

    def start(self):
        """Inicia a simulação."""
        self._running = True
        self._started = True
        self._log(f"[simulação] Lidar iniciado. Distância simulada: {self._read[0]} cm")

    def stop(self):
        """Encerra a simulação. Pode ser chamado mais de uma vez."""
        self._running = False

    def is_open(self):
        """
        Indica se a simulação está ativa.

        Returns:
            bool: True entre `start()` e `stop()`.
        """
        return self._running

    def set_distance(self, distance: float, strength: int = None):
        """
        Define a distância que o Lidar simulado vai informar.

        Pode ser chamado antes ou depois de `start()`.

        Args:
            distance (float): distância simulada, em cm (é convertida para inteiro).
            strength (int, optional): nova força do sinal simulada. Se None, mantém a atual.
        """
        strength = self._read[1] if strength is None else int(strength)
        if int(distance) != self._read[0]:
            self._log(f"[simulação] Lidar: distância simulada {int(distance)} cm")
        self._read = (int(distance), strength, self._read[2])

    def get_read(self):
        """
        Devolve a leitura simulada.

        Returns:
            tuple: (distância em cm, força do sinal, temperatura do chip em °C), ou
                (-1, -1, -1) se `start()` ainda não foi chamado, como no `Lidar` real.
        """
        if not self._started:
            return (-1, -1, -1)
        return self._read

    def get_distance(self, unit: str = "cm"):
        """
        Devolve a distância simulada.

        Args:
            unit (str): unidade: `"cm"` (padrão), `"m"` ou `"mm"`.

        Returns:
            float | None: a distância na unidade escolhida, ou None se ainda não houver
            leitura (antes de `start()`) ou se ela não for confiável (força do sinal abaixo
            de 100 ou igual a 65535, ou distância negativa).

        Raises:
            ValueError: `unit` não é "cm", "m" nem "mm".
        """
        factors = {"cm": 1, "m": 0.01, "mm": 10}
        if unit not in factors:
            raise ValueError(f"Unidade inválida '{unit}'. Use 'cm', 'm' ou 'mm'.")
        distance, strength, _ = self.get_read()
        if distance < 0 or strength < _MIN_STRENGTH or strength == _SATURATED_STRENGTH:
            return None
        return distance * factors[unit]

    def is_obstacle(self, limit_cm: float = 30) -> bool:
        """
        Indica se existe um obstáculo simulado mais perto que o limite.

        Args:
            limit_cm (float): distância limite, em centímetros. Padrão 30.

        Returns:
            bool: True se houver uma leitura válida menor ou igual ao limite
                (False antes de `start()`).
        """
        distance = self.get_distance("cm")
        return distance is not None and distance <= limit_cm

    def __repr__(self):
        return f"VirtualLidar(distance={self._read[0]} cm)"
