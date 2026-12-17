# Controle de Motores DC com Raspberry Pi e Ponte H L298N via interface gráfica(Tkinter)

## FUNCIONAMENTO:

Permite controlar dois motores DC conectados a uma **Raspberry Pi** através de uma **ponte H L298N** usando uma interface gráfica básica.

A classe **Config** da roverlib carrega o `config.yaml`, de onde o exemplo lê os pinos dos motores (`gpio.motor.left` e `gpio.motor.right`) e a calibração (`gpio.motor.calibration`). Com eles, a classe **Motor** cria a instância para controle dos motores, com velocidade inicial 5. A seção `camera` do `config.yaml` não é usada por este exemplo.

```yaml
camera:
  fps: 30
  brigh: 0.25
  saturation: 1
  contrast: 1

gpio:
  motor:
    right: [17, 26] # in3, in4
    left: [25, 16] # in1, in2
    calibration:
      right: 1
      left: 1
```

No PC, os motores são simulados (os comandos aparecem no terminal), então a interface pode ser testada sem a Raspberry Pi.

Posteriormente, chamamos **AppControllerMotor()** para instanciar um objeto app que cria automaticamente a interface utilizada no controle dos motores.

### Estrutura do código (Classes)

O código foi dividido em duas classes com responsabilidades bem definidas:

**1 - Motor:**

**Responsabilidade**: Gerenciar a interação direta com os pinos GPIO e o controle dos motores **(Lógica de Baixo Nível)**.

- Utiliza o `Robot` da RoverLib para controlar os motores (simulados no PC, reais na Raspberry Pi).
- Encapsula as funções básicas de movimento (`forward()`, `backward()`, `left()`, `right()`, `stop()`).
- Gerencia a **velocidade** atual dos motores.

**2 - AppControllerMotor:**

**Responsabilidade**: Gerenciar a Interface Gráfica (Tkinter) e a Lógica de eventos dos botões.

- Cria a janela, botões e labels de velocidade: setas para frente, trás, esquerda e direita (o Rover se move enquanto o botão fica pressionado) e "+ Velocidade" / "- Velocidade" (passos de 10, entre 0 e 100).

- Utiliza uma instância da classe Motor para realizar os comandos de movimento.

- Gerencia o estado dos botões (forward_pressed, etc.) e usa o método `root.after()` do Tkinter para criar um loop de movimento contínuo enquanto o botão é pressionado (detecção de longa pressão).

## REQUISITOS:

- Raspberry Pi (qualquer modelo com GPIO)
- Ponte H L298N
- Dois motores DC
- Python 3
- roverlib

### Conexão dos Motores Ponte H L298N

| Motor          | IN1/IN2 | GPIO Raspberry Pi |
| -------------- | ------- | ----------------- |
| Motor esquerdo | IN1/IN2 | GPIO 25 / GPIO 16 |
| Motor direito  | IN3/IN4 | GPIO 17 / GPIO 26 |

Esses são os pinos do `config.yaml`; se a sua ligação for outra, altere `gpio.motor`.

- **Enable** do L298N deve ser ligado ao VCC adequado (fonte >= 6V).

- **GND** da ponte H deve estar conectado ao GND da Raspberry Pi.

## Uso

1. Atualize o sistema:

```bash
sudo apt update && sudo apt upgrade -y
```

2. Instale Python 3 e pip (caso não tenha):

```bash
sudo apt install python3 python3-pip -y
```

3. Clone o repositório com os drivers:

```bash
git clone "https://github.com/Rover-Project/Rover.git"
```

4. Instale a roverlib a partir do repositório clonado (ela ainda não está no PyPI, e `pip install roverlib` instala outro pacote):

```bash
pip install ./Rover/roverlib
```

Para os demais ajustes (ambiente virtual, GPIO), siga o README da biblioteca. O Tkinter vem com o Python; se faltar no Raspberry Pi OS, instale com `sudo apt install python3-tk`.

5. Execução. Dentro da pasta do exemplo:

```bash
cd examples/roverTkControl
python main.py
```

Ou, a partir da raiz do repositório:

```bash
python -m examples.roverTkControl.main
```


---

