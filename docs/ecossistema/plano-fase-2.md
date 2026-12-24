# Fase 2: plano de ação

| Etapa | Repositórios | Depende de | Marco |
|---|---|---|---|
| 1. Publicar a base | todos | revisão da Fase 1 | dois sites na Vercel e CI verde |
| 2. Sensores e Rover 3.0 | RoverLib, RoverWeb | 1 | montagem 3.0 no visualizador e no simulador |
| 3. RoverBoot | RoverBoot, RoverLib | 1 | `.zip` baixado funciona com `rover run` |
| 4. Documentação | RoverLib-Docs | 2 e 3 | guias de hardware, simulador e RoverBoot |
| 5. Validação em bancada | RoverTest | 2 | roteiro executado no robô e registrado |

As etapas 2 e 3 podem andar em paralelo.

## 1. Publicar a base

- Enviados: `RoverLib`, `RoverWeb`, `RoverBoot` e `RoverTest`. Falta criar o `Rover` novo no GitHub e abrir o PR da branch `reorganizacao` em `RoverLib-Docs`.
- Conferir a visibilidade de cada repositório: os links da documentação só funcionam para os públicos.
- Criar os projetos na Vercel e definir `NEXT_PUBLIC_DOCS_URL` no `RoverWeb`.
- Trocar os links para o GitHub do `RoverLib-Docs` pelo endereço final.

## 2. Sensores e Rover 3.0

- Recuperar o stash do RPLIDAR C1 e das várias câmeras na `RoverLib`, com revisão.
- Criar um catálogo de sensores no `RoverWeb` (um arquivo por sensor: modelo, posição, ligação, seção do `config.yaml`), usado pelo visualizador e pelo simulador.
- Unificar os modelos: o visualizador mostra as montagens novas em `.glb`; o simulador desenha o Rover 1.0 em código (`rover3d.js`).
- Suportar no simulador o Lidar de varredura, a segunda câmera e o ultrassônico.
- **Decisão pendente:** um simulador que rode na Vercel precisa executar Python no navegador (Pyodide), com OpenCV e sem processos. Fazer um protótipo antes de decidir; até lá, a Vercel publica o visualizador e o simulador roda localmente.

## 3. RoverBoot

**Situação:** primeira versão pronta. Falta testar um projeto gerado no robô e com o YOLO real.

- Definir o esquema do projeto (blocos, dependências e conflitos entre eles, como pinos repetidos).
- Usar o template de `rover new` como base única, para o site e o CLI não divergirem.
- Montar o `.zip` no navegador, sem servidor.
- Blocos iniciais: motores, câmera, Lidar, giroscópio, pan-tilt; visão por cor, círculos, linha e YOLO; alvo PC, simulador ou Raspberry Pi.
- Testar no CI: gerar combinações de blocos e rodar cada projeto com `ROVER_SIMULATE=1`.

## 4. Documentação

- Guias "no Rover", "no simulador" e "com o RoverBoot".
- Atualizar `api.json` e conferir a cópia do visualizador no CI.

## 5. Validação em bancada

- Resolver a divergência de pinagem entre o [guia de montagem](../montagem/README.md) e o `config.yaml` padrão.
- Roteiro por versão: `pytest -m hardware`, motores no ar, depois no chão, com resultado registrado.
- Adaptar à RoverLib atual os experimentos que ainda interessam e arquivar os outros.
