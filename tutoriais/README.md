# Tutoriais da RoverLib

Código das aulas da trilha **Aprender** da documentação (`docs/aprender/`), voltada a disciplinas de visão computacional, robótica e inteligência artificial.

| Pasta | Aula |
|---|---|
| `aula1_locomocao/` | Locomoção diferencial e malha aberta |
| `aula2_sensores/` | Sensores de distância, ruído e máquinas de estados |
| `aula3_imagem/` | Imagem digital e espaços de cor |
| `aula4_deteccao/` | Detecção de objetos por cor e forma |
| `aula5_controle/` | Controle realimentado por visão |
| `aula6_projeto/` | Projeto integrador |

Execute os scripts **a partir desta pasta** (`tutoriais/`), por exemplo:

```bash
python aula1_locomocao/primeiros_comandos.py
```

Os scripts das aulas 1 e 2 usam o `config.yaml` (motores e Lidar). Nas aulas 3 a 6, só os scripts que usam a câmera ao vivo (`ajuste_hsv.py`, `camera_ao_vivo.py`, `seguir_objeto.py` e `main.py --real`) usam o `config_visao.yaml`, que acrescenta a câmera (e traz comentada a seção `pan_tilt:`, para a extensão da aula 6); os que usam cenas sintéticas não leem configuração, e o `main.py` no mundo simulado usa o `config.yaml`.

Todos rodam no PC: motores e Lidar são simulados, e as figuras são salvas na pasta `saida/` de cada aula. Os scripts que usam a câmera ao vivo precisam de uma webcam no PC ou da câmera do Rover. No Rover, o mesmo código move o robô de verdade; para testar sem mover as rodas, use `ROVER_SIMULATE=1`.
