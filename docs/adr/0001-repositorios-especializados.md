# ADR 0001: repositórios especializados

- **Situação:** aceita
- **Data:** 2026-12-24

## Contexto

O antigo repositório `Rover`, hoje `RoverLibLegacy`, reunia biblioteca, exemplos, aulas, dois sites de documentação, simulador e material de hardware. O histórico tinha cerca de 200 MB, em boa parte por causa de um ambiente virtual e de vídeos versionados por engano.

## Decisão

Cada responsabilidade fica em um repositório: `Rover` (hardware), `RoverLib`, `RoverWeb`, `RoverBoot`, `RoverLib-Docs` e `RoverTest` (privado).

- Os repositórios novos levam o histórico dos próprios arquivos, filtrado com `git-filter-repo`. Por isso os identificadores de commit mudam em relação ao `RoverLibLegacy`.
- O `RoverLibLegacy` guarda a biblioteca antiga e não é alterado.
- `Rover` passa a ser um repositório novo, só de hardware.
- O histórico já publicado de `RoverLib-Docs` não é reescrito.
- O pacote Python fica na raiz da `RoverLib`.
- O visualizador 3D é mantido no `RoverWeb`; o `RoverLib-Docs` embarca uma cópia, atualizada por script.
- O simulador continua sendo um servidor Python local, porque executa o programa do aluno com a RoverLib de verdade.

## Consequências

- O comando de instalação muda para `pip install ./RoverLib`.
- Clonar a `RoverLib` baixa cerca de 16 MB de histórico, em vez de cerca de 200 MB.
- Mudanças na API da biblioteca exigem atualizar `content/api.json` no `RoverLib-Docs` (`npm run api`).
