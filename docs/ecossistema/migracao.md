# Fase 1: inventário e migração

Origens: o antigo `Rover`, hoje `RoverLibLegacy` (branch `feat/simulador`, com mudanças ainda sem commit), `RoverLib-Docs`, a branch `testes` do legado e `3d_models`.

| Origem | Destino | Observação |
|---|---|---|
| `RoverLibLegacy/roverlib/` | `RoverLib/` (raiz) | com histórico |
| `RoverLibLegacy/examples/`, `rover_setup.sh`, `CHANGELOG.md`, `python-publish.yml` | `RoverLib/` | com histórico; caminhos ajustados |
| `RoverLibLegacy/simulador/` | `RoverWeb/simulador/` | ainda não tinha commits na origem |
| `RoverLibLegacy/docs/*.md`, `docs/api/`, `docs/aprender/` | `RoverLib-Docs/content/` | já existiam lá; entraram `simulador.md` e a atualização de `exemplos.md` |
| `RoverLibLegacy/tutoriais/` | `RoverLib-Docs/tutoriais/` | com histórico |
| `RoverLibLegacy/mkdocs.yml`, `docs/templates`, `stylesheets`, `javascripts`, `deploy_docs.yml` | removidos | substituídos pelo site em Next.js |
| `RoverLibLegacy/docs/assets/` | `Rover/assets/` | só o logo e a pinagem do TF-Luna; as demais já estavam em `RoverLib-Docs`, comprimidas |
| `RoverLibLegacy/assets/` | `Rover/assets/` | sem mudança |
| `RoverLibLegacy@testes:assets/assembly_rover/` | `Rover/docs/montagem/` | guia e esquema elétrico |
| `RoverLibLegacy@testes:bancada/` | `RoverTest/bancada/` | **privado**: descreve o acesso à máquina |
| `RoverLibLegacy@testes:examples/` (7 experimentos) | `RoverTest/experimentos/` | **privado**, com histórico; não adaptados à RoverLib atual |
| `3d_models/` | `Rover/cad/` | com histórico |
| `RoverLib-Docs`: visualizador, modelos `.glb`, lista de componentes e geradores | `RoverWeb/` | versão principal; `RoverLib-Docs` embarca uma cópia (`npm run sync:visualizador`) |
| — | `RoverBoot/` | código escrito na Fase 2 |

## Verificação

| Item | Resultado |
|---|---|
| RoverLib | 379 testes passam, além dos 18 de tutoriais, agora em `RoverLib-Docs` (397 antes) |
| Simulador | 42 testes passam, como antes |
| RoverWeb e RoverLib-Docs | build e typecheck sem erros; visualizador 3D conferido no Firefox |
| `api.json` | idêntico ao ser gerado de novo a partir da RoverLib |
| Hardware real | **não testado** |

A coleta do pytest da RoverLib falhava antes da migração, por haver três arquivos `test_virtual.py`. Foi corrigida com `--import-mode=importlib`.

## Não migrado

- **`rover-benchmark`**: repositório ativo, fora da divisão combinada.
- **Stash "RPLIDAR C1 e varias cameras (Rover 3.0)"**: continua só no clone local antigo da biblioteca. É a base da etapa 2 da Fase 2.
- **Branches antigas** (`modulo_pca`, `refactor`, `motor_refactor`...): continuam em `RoverLibLegacy`, que não é alterado.
