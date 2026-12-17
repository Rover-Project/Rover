# Plugin Lidar (TF-Luna)

Sensor de distância de um ponto (0,2 m a 8 m) via UART. Pelo `Rover`, é acessado como `rover.lidar`.

## Estrutura

```
lidar/
├── __init__.py      # API pública
├── lidar.py         # Lidar: driver real (pySerial)
├── virtual.py       # VirtualLidar: versão simulada
├── exceptions.py    # LidarNotStart, LidarDoNotRespond, LidarNotAvailable
└── tests/
```

## Documentação Técnica

### 1. Especificações de Operação

O sensor TF-Luna opera utilizando o protocolo UART. Para referência, as especificações de configuração são:

- **Baud Rate**: 115200 bps

- **Frequência de Saída**: 100 Hz (Padrão do TF-Luna)

- **Estrutura de pacotes**: 9 bytes por leitura.
  - **_Bytes 0 e 1_**: Cabeçalho (sempre 0x59 0x59)

  - **_Bytes 2 e 3_**: Distância em **cm**

  - **_Bytes 4 e 5_**: Força do sinal

  - **_Bytes 6 e 7_**: Temperatura do chip (°C)

  - **_Byte 8_**: Checksum (verificação de erros: byte menos significativo da soma dos 8 bytes anteriores)

### 2. Uso rápido (API da RoverLib)

O TF-Luna mede a distância de **um único ponto** à frente do sensor (0,2 m a 8 m).

```python
import time
from roverlib.plugins.lidar import Lidar

with Lidar() as lidar:               # start() e stop() automáticos
    time.sleep(0.1)                  # espera a primeira leitura
    print(lidar.get_distance())      # distância em cm (ou None se inválida)
    print(lidar.get_distance("m"))   # também aceita "m" e "mm"

    if lidar.is_obstacle(30):        # obstáculo a 30 cm ou menos?
        print("Pare!")

    dist, forca, temp = lidar.get_read()  # leitura bruta completa
```

O `start()` retorna antes de a primeira leitura chegar. Logo depois dele, `get_distance()` devolve `None`, `is_obstacle()` devolve `False` e `get_read()` devolve `(-1, -1, -1)`. Por isso o exemplo espera cerca de 0,1 s antes de ler.

**Construtor**

```python
Lidar(port="/dev/ttyAMA0", baudrate=115200, bytesize=8, parity="N", stopbits=1, timeout=1)
```

| Parâmetro | Descrição |
|---|---|
| `port` | Arquivo de dispositivo da porta serial. Padrão: `/dev/ttyAMA0` (UART dos pinos GPIO 14 e 15) |
| `baudrate` | Velocidade da comunicação, em bits por segundo. Deve ser a mesma do sensor. Padrão: `115200` |
| `bytesize` | Bits de dados em cada byte. Padrão: `8` |
| `parity` | Bit de paridade: `"N"` (nenhum, padrão), `"E"` (par) ou `"O"` (ímpar) |
| `stopbits` | Bits de parada ao final de cada byte. Padrão: `1` |
| `timeout` | Tempo máximo de espera por dados em cada leitura, em segundos. Padrão: `1` |

O construtor não abre a porta: ela só é aberta no `start()` (ou ao entrar no bloco `with`).

**Métodos**

| Função | Descrição |
|---|---|
| `start()` / `stop()` | Abre a porta e inicia a leitura em segundo plano / encerra tudo. `stop()` pode ser chamado mais de uma vez |
| `is_open()` | `True` se a porta serial estiver aberta |
| `get_distance(unit="cm")` | Distância em `cm`, `m` ou `mm`; `None` se não houver leitura ou se o sinal for fraco (< 100) ou saturado (65535) |
| `is_obstacle(limit_cm=30)` | `True` se houver leitura válida menor ou igual ao limite |
| `get_read()` | Tupla `(distância_cm, força, temperatura_C)`; `(-1, -1, -1)` antes da 1ª leitura |
| `change_config(**settings)` | Altera configurações da porta (ex.: `timeout=2`) e retorna as atuais. Exige o Lidar iniciado |
| `get_reads_until(n)` | Lê `n` bytes brutos (uso avançado/depuração). Exige o Lidar iniciado |
| `clean_in_buffer()` / `clean_out_buffer()` | Descartam os bytes dos buffers de entrada / saída da porta |
| `get_in_buffer()` / `get_out_buffer()` | Quantidade de bytes nos buffers de entrada / saída, ou `None` se a porta não estiver aberta |

Quadros com **checksum inválido são descartados**. Se o chip passar de 65 °C, a leitura é encerrada e a porta é fechada (como em `stop()`), com um aviso no terminal: os valores ficam parados na última leitura até um novo `start()`.

### 3. Pinagem do Lidar

![alt text](image.png)

Com o Lidar nessa posição, os pinos são numerados de 1 a 6, da direita para a esquerda.

- 1. VCC: qualquer pino de 5 V
- 2. RX/SDA: pino 8 (GPIO 14, TX da Raspberry Pi)
- 3. TX/SCL: pino 10 (GPIO 15, RX da Raspberry Pi)
- 4. GND: qualquer pino de terra (GND)
- 5. Entrada de configuração: ligada ao GND, modo I²C; em 3,3 V, modo serial (UART)
- 6. Saída de multiplexação

**Ativar a UART na Raspberry Pi:** em `sudo raspi-config` → *Interface Options* → *Serial Port*, responda **não** ao shell de login pela serial e **sim** à porta serial de hardware. Reinicie a Raspberry Pi. Depois disso, a porta `/dev/ttyAMA0` deve existir.

### 4. Biblioteca usada (pySerial)

A comunicação entre a Raspberry Pi e o TF-Luna usa a biblioteca pySerial, que já é instalada junto com a RoverLib (é uma dependência dela).

> Atenção: o pacote `serial` do PyPI é **outro** projeto e não funciona aqui. O correto é `pyserial` (importado como `import serial`).

Como o driver usa a porta:

- Uma thread em segundo plano, iniciada pelo `start()`, lê os quadros e guarda a última leitura válida. Os métodos `get_read()`, `get_distance()` e `is_obstacle()` só consultam essa leitura, sem esperar a porta.
- Antes de ler, a thread confere a propriedade `in_waiting` da porta (quantidade de bytes no buffer; é uma propriedade, não um método) e só lê quando há pelo menos 9 bytes, um quadro inteiro.
- Para cada quadro, procura o cabeçalho `0x59 0x59`, lê os 7 bytes seguintes e confere o checksum.

### 5. Buffer serial e tempo real

O TF-Luna envia 900 bytes por segundo (100 Hz × 9 bytes). Se o programa demora para consumir os dados, eles se acumulam no buffer da porta e as leituras ficam atrasadas em relação ao mundo real.

Para evitar isso, quando há mais de 517 bytes esperando no buffer (atributo `max_buffer_reads`), o driver descarta tudo com `reset_input_buffer()` e volta a ler a partir dos dados mais novos.

### 6. Simulação

O `VirtualLidar` tem os mesmos métodos de leitura do `Lidar` (`start()`, `stop()`, `is_open()`, `get_read()`, `get_distance()`, `is_obstacle()`) e informa a distância que você definir:

```python
from roverlib.plugins.lidar import VirtualLidar

with VirtualLidar(distance=200) as lidar:
    lidar.is_obstacle(30)     # False
    lidar.set_distance(20)    # simula um obstáculo a 20 cm
    lidar.is_obstacle(30)     # True
```

Construtor: `VirtualLidar(distance=200, strength=1000, temperature=30.0, verbose=True, **opcoes_da_porta)`. As opções do Lidar real (`port`, `baudrate`...) são aceitas e ignoradas. `set_distance(distance, strength=None)` muda a leitura simulada a qualquer momento.

Diferenças em relação ao `Lidar` real:

| Situação | `Lidar` | `VirtualLidar` |
|---|---|---|
| Logo após `start()` | ainda sem leitura: `None` / `False` / `(-1, -1, -1)` | a leitura já está disponível |
| Antes de `start()` ou depois de `stop()` | não lança erro: os três métodos usam a última leitura recebida; sem nenhuma leitura, devolvem `(-1, -1, -1)`, `None` e `False` | `get_read()`, `get_distance()` e `is_obstacle()` lançam `LidarNotStart` |
| `change_config()`, `get_reads_until()`, métodos de buffer | existem | não existem |

O `rover.lidar` usa o `VirtualLidar` automaticamente quando o `pyserial` ou a porta serial não estão disponíveis (PC), com `simulate: true` na seção `lidar:` ou com `ROVER_SIMULATE=1` (a variável só vale com `simulate: auto`). A distância inicial vem de `simulated_distance` (padrão 200 cm). O `rover.lidar` já vem iniciado.

### 7. Exceções

Todas herdam de `RoverLibError`, exceto o `ValueError` de unidade inválida:

| Exceção | Quando | Também é um |
|---|---|---|
| `LidarNotAvailable` | criar um `Lidar` sem o `pyserial` instalado | `HardwareNotAvailable`, `ModuleNotFoundError` |
| `LidarNotStart` | a porta serial não abre no `start()`; `change_config()` ou `get_reads_until()` com o Lidar não iniciado; no `VirtualLidar`, leitura antes de `start()` | `RuntimeError` |
| `LidarDoNotRespond` | `get_reads_until()` não recebe nenhum byte até o `timeout` | `RuntimeError` |
| `ValueError` | `get_distance()` com unidade diferente de `"cm"`, `"m"` e `"mm"`; `change_config()` com um nome que não é configuração da porta | — |

### 8. Testes

Na pasta `roverlib/` do repositório:

```bash
python -m pytest src/roverlib/plugins/lidar
```

Os testes rodam no PC, sem hardware. O `Lidar` é testado com uma porta serial simulada que envia quadros do TF-Luna.
