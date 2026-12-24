# Fase 1: inventário e migração

Origens: `Rover` (branch `feat/simulador`, com mudanças ainda sem commit), `roverlib_docs`, a branch `testes` de `Rover` e `3d_models`.

| Origem | Destino | Observação |
|---|---|---|
| `Rover/roverlib/` | `RoverLib/` (raiz) | com histórico |
| `Rover/examples/`, `rover_setup.sh`, `CHANGELOG.md`, `python-publish.yml` | `RoverLib/` | com histórico; caminhos ajustados |
| `Rover/simulador/` | `RoverWeb/simulador/` | ainda não tinha commits na origem |
| `Rover/docs/*.md`, `docs/api/`, `docs/aprender/` | `roverlib_docs/content/` | já existiam lá; entraram `simulador.md` e a atualização de `exemplos.md` |
| `Rover/tutoriais/` | `roverlib_docs/tutoriais/` | com histórico |
| `Rover/mkdocs.yml`, `docs/templates`, `stylesheets`, `javascripts`, `deploy_docs.yml` | removidos | substituídos pelo site em Next.js |
| `Rover/docs/assets/` | `Rover/assets/` | só o logo e a pinagem do TF-Luna; as demais já estavam em `roverlib_docs`, comprimidas |
| `Rover/assets/` | `Rover/assets/` | sem mudança |
| `Rover@testes:assets/assembly_rover/` | `Rover/docs/montagem/` | guia e esquema elétrico |
| `Rover@testes:bancada/` | `RoverTest/bancada/` | **privado**: descreve o acesso à máquina |
| `Rover@testes:examples/` (7 experimentos) | `RoverTest/experimentos/` | **privado**, com histórico; não adaptados à RoverLib atual |
| `3d_models/` | `Rover/cad/` | com histórico |
| `roverlib_docs`: visualizador, modelos `.glb`, lista de componentes e geradores | `RoverWeb/` | versão principal; `roverlib_docs` embarca uma cópia (`npm run sync:visualizador`) |
| — | `RoverBoot/` | só README e `.gitignore`; código na Fase 2 |

## Verificação

| Item | Resultado |
|---|---|
| RoverLib | 379 testes passam, além dos 18 de tutoriais, agora em `roverlib_docs` (397 antes) |
| Simulador | 42 testes passam, como antes |
| RoverWeb e roverlib_docs | build e typecheck sem erros; visualizador 3D conferido no Firefox |
| `api.json` | idêntico ao ser gerado de novo a partir da RoverLib |
| Hardware real | **não testado** |

A coleta do pytest da RoverLib falhava antes da migração, por haver três arquivos `test_virtual.py`. Foi corrigida com `--import-mode=importlib`.

## Não migrado

- **`rover_esp32`**: não está na divisão combinada, e os firmwares têm credenciais de Wi-Fi no histórico.
- **`rover-benchmark`**: repositório ativo, também fora da divisão combinada.
- **Stash "RPLIDAR C1 e varias cameras (Rover 3.0)"**: continua só no clone local antigo de `Rover`. É a base da etapa 2 da Fase 2.
- **Branches antigas** (`modulo_pca`, `refactor`, `motor_refactor`...): continuam em `Rover`.
