# Sensores

## Lidar TF-Luna

Mede a distância de um único ponto à frente do sensor. Pelo `Rover`, é acessado como `rover.lidar`.

A faixa garantida pelo fabricante vai de **0,2 m a 8 m**. Abaixo de 20 cm o sensor ainda responde (nos testes, uma mão a 7–8 cm foi lida corretamente), mas sem precisão garantida: para detectar obstáculos, use limites de 20 cm ou mais em `is_obstacle()`.

```python
import time
from roverlib import Lidar

with Lidar() as lidar:
    time.sleep(0.1)     # espera a primeira leitura
    if lidar.is_obstacle(30):
        print("Obstáculo a menos de 30 cm!")
```

As leituras chegam em segundo plano. Logo após `start()` (ou ao entrar no `with`) ainda não há leitura: `get_distance()` devolve `None` e `is_obstacle()` devolve `False`. Por isso o exemplo espera um pouco antes de consultar o sensor; em um laço que lê o Lidar várias vezes, basta ignorar o `None` das primeiras chamadas.

Se a temperatura do chip passar de 65 °C, o Lidar é desligado por segurança (com um aviso no terminal).

::: roverlib.plugins.lidar.lidar.Lidar

## Lidar simulado

Usado pelo `rover.lidar` fora da Raspberry Pi. A distância é a que você definir com `set_distance()`.

O `VirtualLidar` se comporta como o Lidar real: antes do primeiro `start()` não há leitura (`get_read()` devolve `(-1, -1, -1)`, `get_distance()` devolve `None` e `is_obstacle()` devolve `False`), e depois de `stop()` as funções devolvem a última leitura. A única diferença é que a leitura simulada já está disponível logo após `start()`, sem esperar o primeiro quadro. Pelo `rover.lidar` nada disso aparece, porque o `Rover` já chama `start()`.

```python
rover.lidar.set_distance(20)     # simula um obstáculo a 20 cm
rover.lidar.is_obstacle(30)      # True
```

::: roverlib.plugins.lidar.virtual.VirtualLidar
