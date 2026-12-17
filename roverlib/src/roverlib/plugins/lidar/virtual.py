"""
Lidar simulado, com a mesma interface de Lidar.
Usado pelo Rover fora da Raspberry Pi (ou quando a simulação é pedida).
"""
from .exceptions import LidarNotStart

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

    Diferenças em relação ao `Lidar` real: a leitura está disponível logo após `start()`
    (não é preciso esperar), e `get_read()`, `get_distance()` e `is_obstacle()` lançam
    `LidarNotStart` se forem chamados antes de `start()` ou depois de `stop()`. Nessa
    situação, o `Lidar` real não lança erro: devolve (-1, -1, -1), None e False.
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
            tuple: (distância em cm, força do sinal, temperatura do chip em °C).

        Raises:
            LidarNotStart: a simulação não foi iniciada com `start()` (ou já foi encerrada).
        """
        if not self._running:
            raise LidarNotStart("O Lidar simulado não foi iniciado. Chame start().")
        return self._read

    def get_distance(self, unit: str = "cm"):
        """
        Devolve a distância simulada.

        Args:
            unit (str): unidade: `"cm"` (padrão), `"m"` ou `"mm"`.

        Returns:
            float | None: a distância na unidade escolhida, ou None se a leitura não for
            confiável (força do sinal abaixo de 100 ou igual a 65535, ou distância negativa).

        Raises:
            ValueError: `unit` não é "cm", "m" nem "mm".
            LidarNotStart: a simulação não foi iniciada com `start()` (ou já foi encerrada).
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
            bool: True se houver uma leitura válida menor ou igual ao limite.

        Raises:
            LidarNotStart: a simulação não foi iniciada com `start()` (ou já foi encerrada).
        """
        distance = self.get_distance("cm")
        return distance is not None and distance <= limit_cm

    def __repr__(self):
        return f"VirtualLidar(distance={self._read[0]} cm)"
