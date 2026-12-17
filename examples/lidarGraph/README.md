# MONITOR EM TEMPO REAL DAS INFORMAÇÕES ADQUIRIDAS PELO LIDAR

## FUNCIONAMENTO:

O script lidarGraph tem como objetivo a plotagem em tempo real das informações adquiridas pelo Lidar em um gráfico de linhas.

A classe `LidarMonitorApp` (em `src/lidar_monitor.py`) inicia o Lidar com a porta e o baudrate do `config.yaml` e monta a janela do gráfico em **_setup_graph()**: a fig (plano de fundo) e os dois eixos do gráfico (para melhor visualização, a distância é plotada em um plano diferente da força e da temperatura), com títulos e legendas.

O método **_update_graph()** captura a última leitura do Lidar (`get_read()`) e armazena as informações em três listas: distância, força do sinal e temperatura do chip, guardando no máximo `max_points` leituras. Com essas, atualiza o x e y das linhas plotadas a partir da função **set_data()**, e a estrutura desse a partir da **set_xlim()**, retornando as linhas atualizadas para o renderizador da animação.

Em **run()**, a função **FuncAnimation()** do Matplotlib chama **_update_graph()** a cada `interval_ms` milissegundos, até a janela ser fechada.

## config.yaml

```yaml
lidar:
  port: "/dev/ttyAMA0"   # UART dos GPIO 14/15 (na Pi 5, /dev/serial0 aponta para a porta de depuração)
  baudrate: 115200
graph:
  max_points: 50
  interval_ms: 30
```

# Estrutura
```bash
LidarGraph/
│
├── config.yaml
├── main.py
├── README.md
└── src/
    ├── __init__.py
    └── lidar_monitor.py
```

## REQUISITOS DO SCRIPT:

REQUISITOS PARA RODAR O SCRIPT

Para garantir o funcionamento da plotagem em tempo real, o ambiente deve possuir:

- Python 3.x: Interpretador base.

- roverLib: Biblioteca core do projeto para interface com o hardware.

- Matplotlib: Responsável pela renderização gráfica e motor de animação (já é dependência da roverLib).

- Hardware: Sensor Lidar TF-Luna conectado pela serial (UART) da Raspberry Pi, na porta do `config.yaml`. **Só roda na Raspberry Pi**: o exemplo não usa o Lidar simulado e, sem o sensor, encerra com o erro "O Lidar não iniciou".

## COMO RODAR:

**1. Conexão do Hardware**: Certifique-se de que o Lidar está alimentado e com os pinos de dados (RX/TX) conectados corretamente ao controlador.

2. Atualize o instalador de pacotes do sistema.

```bash
sudo apt update && sudo apt upgrade -y
```

3. Instale Python 3 e pip (caso não tenha):

```bash
sudo apt install python3 python3-pip -y
```

```bash
git clone "https://github.com/Rover-Project/Rover.git"
```

4. Instale a roverlib a partir do repositório clonado (ela ainda não está no PyPI, e `pip install roverlib` instala outro pacote):

```bash
pip install ./Rover/roverlib
```

Para os demais ajustes (serial, ambiente virtual), siga o README da biblioteca.

5. Execução. Dentro da pasta do exemplo:

```bash
cd examples/lidarGraph
python main.py
```

Ou, a partir da raiz do repositório:

```bash
python -m examples.lidarGraph.main
```

6. Interação: Uma janela do Matplotlib será aberta. O gráfico será atualizado automaticamente até que a janela seja fechada ou o processo interrompido com Ctrl+C.

---
