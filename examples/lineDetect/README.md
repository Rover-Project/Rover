# Script inicial para detecção de linhas 

> **Aviso:** Este exemplo está com erro conhecido e ainda não funciona.

O exemplo detecta linhas na imagem da câmera ao vivo e decide como mover o Rover, em dois modos: **road** (pista entre duas linhas) e **line** (uma única linha).

**Só roda na Raspberry Pi**: usa a câmera da Raspberry Pi (`Camera`, Picamera2, com a imagem invertida verticalmente) em 640x640, sem fallback para webcam, e os motores do Rover.

## Implementação 

- Tecnica de detecção de linhas: Usa transformada de Hough para detectar as linhas 

- Realizar um pré-processamento básico:
    
    - Conversão para escala de cinza.
    - Filtro de passas baixas para amenizar detalhes internos 
    - Detecção de bordas 
    - Região de interesse (ROI) em forma de trapézio na parte de baixo da imagem

- No modo **road**, as linhas são separadas em esquerda e direita, suavizadas com as últimas detecções e a pista entre elas é pintada de verde. No modo **line**, é desenhada a linha média.

- O erro (distância entre o centro da imagem e o centro da pista ou da linha) é mostrado na tela e usado para ajustar a velocidade dos motores.

- Teclas (na janela da imagem):

    - `s`: inicia o Rover (ainda sem modo)
    - `r`: modo road (depois de `s`)
    - `l`: modo line (depois de `s`)
    - `c`: reseta o modo
    - `q`: encerra

- Configuração (`config.yaml`): pinos e calibração dos motores em `gpio.motor`.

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

- Uso

Dentro da pasta do exemplo:

```bash
cd examples/lineDetect
python main.py
```

Ou, a partir da raiz do repositório:

```bash
python -m examples.lineDetect.main
```