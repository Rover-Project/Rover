# Módulo de Processamento de Imagem - Estrutura Funcional

Este módulo é responsável pelo **pré-processamento de imagens** capturadas pelo Rover, fornecendo ferramentas reutilizáveis para corte de imagem, ajuste de brilho, segmentação por cor e detecção de bordas.

O objetivo é **padronizar e simplificar** operações comuns de visão computacional antes de etapas como detecção, navegação ou tomada de decisão.

---

## Estrutura

````
processing/
├── __init__.py         # Inicialização do módulo
└── processing_image.py # Ferramentas de pré-processamento de imagem
````

---

## Classe Principal

### ProcessingImage (`processing_image.py`)
Classe utilitária com métodos de classe (`@classmethod`) para processamento de imagens usando **OpenCV** e **NumPy**. Chame os métodos direto na classe, sem criar objeto.

Não mantém estado interno — todos os métodos recebem e retornam imagens (`numpy array`). As imagens coloridas devem estar em **BGR**, a ordem de cores do OpenCV e da câmera do Rover (Picamera2 e webcam).

```python
from roverlib.modules.processing.processing_image import ProcessingImage
# ou: from roverlib import ProcessingImage
```

---

## Funcionalidades

### 1. Corte de Imagem (ROI)

`cutImage(frame, region_interest)`

Corta um frame em uma **região de interesse** definida pelo usuário. A região é `(x, y, largura, altura)`, em pixels, com `(x, y)` no canto superior esquerdo do recorte. A imagem devolvida tem `altura` linhas e `largura` colunas.

**Uso:**
```python
roi = (100, 50, 300, 200)  # x, y, largura, altura
cropped = ProcessingImage.cutImage(frame, roi)   # pixels de x=100 a 399 e de y=50 a 249
```
---

### 2. Ajuste de Brilho (Correção Gamma)

`ligh_adjustment(img, gamma=1.9)` (o nome do método é escrito assim, sem o "t")

Realiza ajuste de brilho usando correção gamma.

* gamma > 1: escurece a imagem

* gamma < 1: clareia a imagem

* gamma = 1: não muda

**Uso:**
```python
adjusted = ProcessingImage.ligh_adjustment(frame, gamma=1.8)
```

---

### 3. Segmentação por Cor (HSV)

`color_segmentation(img, low_color1=(0, 120, 70), upper_color1=(10, 255, 255), low_color2=(170, 120, 70), upper_color2=(180, 255, 255))`

Converte a imagem (BGR) para HSV e marca os pixels que estão em **algum dos dois intervalos**. Por padrão, segmenta o vermelho, que fica nas duas pontas da escala de matiz (0–10 e 170–180). Os valores seguem a escala HSV do OpenCV: matiz de 0 a 180, saturação e valor de 0 a 255.

Depois, a máscara é limpa (remoção de ruído e preenchimento de buracos) e suavizada com um desfoque gaussiano. Por isso, **a máscara não é binária**: o branco (255) marca a cor, o preto (0) o resto, e as bordas das regiões ficam com tons de cinza intermediários. Se precisar só de 0 e 255, aplique um limiar:

```python
_, binaria = cv2.threshold(mask, 127, 255, cv2.THRESH_BINARY)
```

**Uso:**
```python
mask = ProcessingImage.color_segmentation(frame)
```
Para outra cor, passe os **dois** intervalos. Se a cor precisa de um intervalo só, repita-o no segundo par; senão, o segundo par continua com o padrão (170–180) e os vermelhos dessa faixa também entram na máscara:
```python
verde = ((35, 100, 100), (85, 255, 255))
mask = ProcessingImage.color_segmentation(
    frame,
    low_color1=verde[0], upper_color1=verde[1],
    low_color2=verde[0], upper_color2=verde[1],
)
```
---

### 4. Segmentação Dupla por Cor

`color_dual_segmentation(img, gamma=2.3, low_color1=..., upper_color1=..., low_color2=..., upper_color2=...)` (intervalos com os mesmos padrões de `color_segmentation`)

Executa uma segmentação dupla, combinando:

* Segmentação em imagem normal

* Segmentação em imagem escurecida (gamma ajustado)

Essa abordagem melhora a detecção em condições de iluminação adversas, como reflexos que apagam a cor do objeto. A máscara tem o mesmo tamanho da imagem e também tem bordas em tons de cinza.

**Uso:**
```python
mask = ProcessingImage.color_dual_segmentation(frame)
```
---

### 5. Detecção de Bordas

`edge_filter(img, theres1=50, theres2=150)`

Aplica o filtro de bordas Canny. `theres1` é o limiar inferior (bordas mais fracas são descartadas) e `theres2`, o superior (bordas mais fortes são sempre mantidas). Use uma imagem em tons de cinza ou uma máscara. A saída é binária, com as bordas em branco.

**Uso:**
```python
edges = ProcessingImage.edge_filter(mask, theres1=50, theres2=150)
```
---

## Compatibilidade

Este módulo é independente de hardware e pode ser executado:

* No computador local (Linux, Windows, WSL)

* Na Raspberry Pi

---

## Dependências

Este módulo depende das seguintes bibliotecas, já instaladas junto com a RoverLib:

* opencv-python

* numpy



