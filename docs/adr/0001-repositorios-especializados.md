# ADR 0001: repositórios especializados

- **Situação:** aceita
- **Data:** 2026-12-24

## Contexto

O repositório `Rover` reunia biblioteca, exemplos, aulas, dois sites de documentação, simulador e material de hardware. O histórico tinha cerca de 200 MB, em boa parte por causa de um ambiente virtual e de vídeos versionados por engano.

## Decisão

Cada responsabilidade fica em um repositório: `Rover` (hardware), `RoverLib`, `RoverWeb`, `RoverBoot`, `roverlib_docs` e `RoverTest` (privado).

- Os repositórios novos levam o histórico dos próprios arquivos, filtrado com `git-filter-repo`. Por isso os identificadores de commit mudam em relação ao `Rover`.
- O histórico já publicado de `Rover` e `roverlib_docs` não é reescrito.
- O pacote Python fica na raiz da `RoverLib`.
- O visualizador 3D é mantido no `RoverWeb`; o `roverlib_docs` embarca uma cópia, atualizada por script.
- O simulador continua sendo um servidor Python local, porque executa o programa do aluno com a RoverLib de verdade.

## Consequências

- O comando de instalação muda para `pip install ./RoverLib`.
- Clonar a `RoverLib` baixa cerca de 16 MB de histórico, em vez de cerca de 200 MB.
- Mudanças na API da biblioteca exigem atualizar `content/api.json` no `roverlib_docs` (`npm run api`).
