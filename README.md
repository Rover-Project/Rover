# Rover

<p align="center"><img src="assets/logo-Rover.png" alt="Logo do Projeto Rover" width="200" /></p>

Hardware do **Rover**, robô do Projeto ROVER (*Robotic Optical Vehicle for Embedded Recognition*) do Departamento de Computação da UFPI: modelos 3D, montagem, ligações elétricas e decisões de engenharia.

| Pasta | Conteúdo |
|---|---|
| [`cad/`](cad/README.md) | modelos 3D das peças impressas |
| [`docs/montagem/`](docs/montagem/README.md) | montagem e esquema elétrico |
| [`docs/adr/`](docs/adr/) | decisões de engenharia (ADRs) |
| [`docs/ecossistema/`](docs/ecossistema/) | migração dos repositórios e próximas etapas |
| [`next_steps/`](next_steps/plano-de-acao.md) | plano de ação: melhorias, acesso remoto e simulador multiplataforma |
| [`assets/`](assets/README.md) | manuais e pinagens de referência |

## Hardware

| Componente | Modelo |
|---|---|
| Computador | Raspberry Pi 5 |
| Motores | 2 motores DC com ponte-H L298N |
| Câmera | Arducam IMX519 (16 MP, autofoco) |
| Distância | Lidar TF-Luna (UART) |
| Servos da câmera (pan-tilt) | PAN 360° + TILT 180° via PCA9685 (I²C) |
| Giroscópio | MPU6050 (I²C, no mesmo barramento do PCA9685) |

## Ecossistema

| Repositório | Papel |
|---|---|
| **Rover** | hardware, CAD e montagem |
| [RoverLib](https://github.com/Rover-Project/RoverLib) | biblioteca Python que controla o robô |
| [RoverLib-Docs](https://github.com/Rover-Project/RoverLib-Docs) | [documentação de uso e aulas](https://roverlibdocs.vercel.app) |
| [RoverWeb](https://github.com/Rover-Project/RoverWeb) | simulador e [visualizador 3D](https://roverweb-hazel.vercel.app) |
| [RoverBoot](https://github.com/Rover-Project/RoverBoot) | [gerador de projetos](https://roverboot.vercel.app) |

A versão antiga da biblioteca está arquivada em [RoverLibLegacy](https://github.com/Rover-Project/RoverLibLegacy).
