# Módulo de Visão - Estrutura Funcional

O módulo de visão é responsável por **interpretar imagens capturadas pela câmera do Rover** e extrair informações relevantes para navegação e tomada de decisão.

Ele utiliza técnicas de **visão computacional clássica com OpenCV**, integrando diretamente com o módulo de processamento de imagem.

---

## Estrutura

````
vision/
├── __init__.py     # Inicialização do módulo
├── visionModule.py # Implementação principal do sistema de visão
└── tests/          # testes (rodam sem câmera)
````
---

## Classe Principal

### VisionModule (`visionModule.py`)

Classe responsável por **processar frames da câmera** e gerar informações como:

- desvio da linha para navegação
- detecção de obstáculos
- detecção de círculos (alvos, sinais, etc.)

Os dois detectores de círculo são métodos de classe (use sem criar objeto) e recebem uma **máscara**. O seguidor de linha e o detector de obstáculos precisam de um objeto criado com a resolução dos frames e recebem o frame em **BGR**.

---

## Inicialização

```python
from roverlib.modules.vision.visionModule import VisionModule
# ou: from roverlib import VisionModule

vision = VisionModule(resolution=(640, 480))   # (largura, altura) dos frames
```

Ao criar o objeto, aparece no terminal:

```
Módulo de Visão inicializado. Resolução esperada: 640x480
```

## Funcionalidades
### 1. Detecção de Círculos — Transformada de Hough

`houghCircleDetect(img, dp=1.3, minDist=50, canny=100, accumulation=40, minRadius=5, maxRadius=300)`

Detecta círculos em uma máscara usando HoughCircles. Antes, extrai as bordas da máscara (Canny) e as fecha com um filtro elíptico, o que ajuda com objetos redondos vistos um pouco de lado.

| Parâmetro | Descrição |
|---|---|
| `img` | Máscara (branco = objeto), por exemplo de `ProcessingImage.color_segmentation()` |
| `dp` | Resolução do acumulador do Hough (1 = resolução da imagem). Padrão: `1.3` |
| `minDist` | Distância mínima entre centros de círculos, em pixels. Padrão: `50` |
| `canny` | Limiar superior do Canny interno do Hough. Padrão: `100` |
| `accumulation` | Votos necessários para aceitar um círculo; menor encontra mais círculos, inclusive falsos. Padrão: `40` |
| `minRadius`, `maxRadius` | Menor e maior raio procurados, em pixels. Padrão: `5` e `300` |

**Uso:**
```python
from roverlib.modules.processing.processing_image import ProcessingImage

mask = ProcessingImage.color_segmentation(frame)
circle, edges = VisionModule.houghCircleDetect(mask)

if circle is not None:
    x, y, r = circle
```
**Retorna** a tupla `(circulo, bordas)`:

* `circulo`: `(x, y, raio)` em pixels (inteiros) do círculo **mais votado** pelo Hough (não necessariamente o maior), ou `None` se nenhum for encontrado

* `bordas`: a imagem de bordas usada na detecção

---

### 2. Detecção de Círculos via Contorno (Canny + área)

`circleCannyDetect(img, MINRADIUS=3, MINAREA=300, canny=(70, 150))`

Alternativa à Hough, baseada em:

* Detecção de contornos (Canny com os limiares `canny`)

* Comparação da área de cada contorno com a área do círculo que o envolve: quanto mais parecidas, mais redondo é o objeto

Contornos com área menor que `MINAREA` (pixels²) ou raio até `MINRADIUS` (pixels) são descartados.

**Uso:**
```python
circle = VisionModule.circleCannyDetect(mask)
```

**Retorna** `(x, y, raio)` do contorno mais redondo, desde que a diferença de área fique abaixo de 35%, ou `None`.

---

### 3. Seguimento de Linha (Line Following)

`process_frame_for_line_following(frame)`

Processa o frame (BGR) para detectar uma linha **branca** e calcular o desvio do centro. Só os **20% de baixo** da imagem, logo à frente do Rover, são analisados. Esse valor pode ser usado diretamente pelo módulo de movimento para controle de direção.

**Uso:**
```python
desvio, frame_debug = vision.process_frame_for_line_following(frame)
```
**Retorno:**

* `desvio`: valor entre -1.0 (linha toda à esquerda) e 1.0 (toda à direita); 0.0 significa linha centralizada **ou não encontrada**

* `frame_debug`: cópia do frame com marcações visuais (centro da linha, linha central e o valor do desvio)

Se `frame` for `None` (falha na captura, por exemplo), devolve `(0.0, None)`: verifique `frame_debug` antes de mostrá-lo com `cv2.imshow()`.

---

### 4. Detecção de Obstáculos

`detect_obstacle(frame, min_area_threshold=5000, color_range=None)`

Detecta objetos à frente do rover com base em:

* Cor (HSV), a partir do frame em BGR

* Área mínima: o maior objeto da cor precisa ter mais de `min_area_threshold` pixels

Por padrão, detecta objetos vermelhos (ex: bolas, balões), com os intervalos de matiz 0–10 e 160–180.

**Uso:**
```python
obstacle, frame_debug = vision.detect_obstacle(frame)
```
**Com cor personalizada** (`color_range=(hsv_inferior, hsv_superior)`):
```python
lower = (35, 100, 100)
upper = (85, 255, 255)

obstacle, _ = vision.detect_obstacle(frame, color_range=(lower, upper))
```

> **Atenção:** com `color_range`, o código atual troca o segundo intervalo por `[0, 0, 0]`–`[0, 0, 0]`, e esse intervalo também marca os pixels totalmente pretos. Em cenas com regiões pretas, elas podem ser contadas como obstáculo.

**Retorna** `(detectado, frame_debug)`: `detectado` é `True` se houver obstáculo, e `frame_debug` é uma cópia com o objeto marcado. Se `frame` for `None`, devolve `(False, None)`.

---

## Integração com o módulo de processamento

O módulo de visão utiliza diretamente:
```python
from roverlib.modules.processing.processing_image import ProcessingImage
```

Função utilizada internamente:

* `edge_filter` (no `houghCircleDetect`)

A máscara que os detectores de círculo recebem normalmente vem de `ProcessingImage.color_segmentation()` ou `color_dual_segmentation()`, chamadas pelo seu programa.

---

## Dependências

Este módulo depende das seguintes bibliotecas, já instaladas junto com a RoverLib:

* opencv-python

* numpy

## Testes

Na pasta `roverlib/` do repositório:

```bash
python -m pytest src/roverlib/modules/vision
```
