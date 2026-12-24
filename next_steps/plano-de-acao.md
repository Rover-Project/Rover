# Próximos passos do ecossistema ROVER

Escrito em 24/12/2026. Continua o [plano da fase 2](../docs/ecossistema/plano-fase-2.md).

| Parte | Objetivo | Resultado |
|---|---|---|
| [A. Melhorias](#a-melhorias-no-que-já-existe) | deixar a base confiável | tudo testado no Rover real e no CI |
| [B. Rover Remoto](#b-rover-remoto-terminal-e-área-de-trabalho) | comandar o Rover pelo terminal e ver a área de trabalho dele | aplicativo que conecta por SSH |
| [C. Simulador](#c-simulador-multiplataforma) | um CoppeliaSim bem mais simples, para o Rover | aplicativo para Windows, Linux e macOS |

**Tamanho das etapas:** P (uma mudança pequena), M (algumas partes) ou G (várias partes ou muita incerteza). São comparações entre etapas, não prazos.

## Ordem sugerida

1. A1 e A2: validar o Rover real e fechar as lacunas de teste.
2. B1 e B2: comandos pelo terminal. É a parte com maior ganho imediato, porque facilita todos os testes no robô.
3. C1: protótipo do instalador do simulador, que tem o maior risco técnico.
4. B3: área de trabalho remota.
5. C2 em diante: editor de cenas, robôs e física.
6. B4: aplicativo com janela, com a mesma base visual do simulador.

B e C podem andar em paralelo se houver pessoas para isso.

---

## A. Melhorias no que já existe

### A1. Validar no Rover real (prioridade alta)

| Ação | Onde | Tamanho | Pronto quando |
|---|---|---|---|
| Resolver o conflito de pinos: o guia de montagem usa 5, 6, 12 e 13; o `config.yaml` usa 17, 26, 25 e 16 | Rover, RoverLib | P | há uma pinagem só, conferida na fiação |
| Confirmar se os motores giram. O `CHANGELOG` da RoverLib registra um problema de bateria, ponte-H ou ligações | Rover | P | as quatro etapas do super teste passam |
| Rodar o super teste e guardar o relatório | RoverTest | P | há um relatório aprovado por versão da RoverLib |
| Testar o `instalar.sh` em um Raspberry Pi OS recém-gravado | RoverLib | M | um projeto do RoverBoot roda sem passos manuais |
| Medir o Rover e corrigir o `rover.json`, que hoje tem várias estimativas | RoverWeb | P | a mesma rotina percorre distâncias parecidas no simulador e no robô |

### A2. Fechar lacunas de teste e publicação (prioridade alta)

| Ação | Onde | Tamanho | Por quê |
|---|---|---|---|
| Rodar no CI os testes de `simulador/tests` | RoverWeb | P | hoje o CI só verifica o site; uma mudança pode quebrar o simulador sem aviso |
| Rodar esses testes também no Windows e no macOS | RoverWeb | M | encerrar o programa do aluno segue outro caminho no Windows; é requisito da parte C |
| Rodar o super teste simulado no CI | RoverTest | M | o repositório ainda não tem CI |
| Conferir no CI se a cópia do visualizador está igual à do RoverWeb | RoverLib-Docs | P | o comando existe, mas depende de alguém lembrar |
| Incluir o arquivo `LICENSE` | RoverWeb, RoverBoot, RoverLib-Docs, Rover | P | só a RoverLib tem o arquivo; os sites dizem que o código é MIT |
| Publicar versões numeradas da RoverLib | RoverLib | M | os projetos do RoverBoot instalam a `main`, que pode mudar no meio de uma aula |

### A3. Melhorar o uso (prioridade média)

| Ação | Onde | Tamanho |
|---|---|---|
| Escolher a versão da RoverLib no projeto gerado | RoverBoot | P |
| `rover doctor`: conferir câmera, I²C, serial, motores e energia e dizer o que fazer | RoverLib | M |
| Exemplos prontos para abrir no RoverBoot em cada aula | RoverLib-Docs | P |
| Unificar o Rover do visualizador (`.glb`) e o do simulador (desenhado em código) | RoverWeb | M |
| Suportar o Lidar de varredura (RPLIDAR C1), os encoders e a segunda câmera | RoverLib, RoverWeb | G |

O suporte ao hardware novo da montagem SLAM merece um plano próprio, depois de A1.

---

## B. Rover Remoto: terminal e área de trabalho

### O que a pessoa poderá fazer

```text
rover-remote connect usuario@endereco     # guarda a conexão
rover-remote status                       # bateria*, temperatura, sensores, programa em execução
rover-remote send forward 40 --time 2     # um comando
rover-remote console                      # vários comandos, em sequência
rover-remote drive                        # dirigir pelo teclado
rover-remote push meu_projeto             # envia o projeto
rover-remote run meu_projeto              # executa e mostra a saída
rover-remote stop                         # para tudo
rover-remote desktop                      # abre a área de trabalho do Rover
```

\* A bateria só aparece quando o Rover tiver um medidor, como o INA219 da lista de componentes.

### Como funciona

```text
 Computador                                  Raspberry Pi
┌─────────────────────┐                     ┌───────────────────────────┐
│ rover-remote        │                     │ rover agent               │
│  terminal ou janela │──── SSH (porta 22) ─│  RoverLib → motores,      │
│                     │   comandos (JSON)   │  câmera e sensores        │
│  tela remota        │──── túnel SSH ──────│ wayvnc → área de trabalho │
└─────────────────────┘                     └───────────────────────────┘
```

- **Agente no Rover (`rover agent`, na RoverLib):** único processo que controla o hardware. Recebe uma mensagem JSON por linha e responde da mesma forma.
- **Cliente no computador (repositório novo, `RoverRemote`):** Python, com os comandos acima.
- **SSH para tudo:** o cliente inicia o agente com `ssh usuario@rover rover agent --stdio`. Assim, não abrimos outra porta na rede nem criamos outro sistema de senhas.
- **Sem robô:** o agente usa a RoverLib normal, então o cliente pode ser testado com os motores simulados e, com um pequeno ajuste, no simulador.

### Segurança dos movimentos

Estes itens fazem parte da primeira versão, não são melhorias futuras:

1. **Homem-morto:** ao dirigir, o cliente envia um sinal várias vezes por segundo. Sem sinal por 0,5 s, o agente para as rodas. A base é o `command_timeout`, que a RoverLib já tem.
2. **Conexão perdida:** quando o SSH cai, o agente para os motores e encerra.
3. **Um controlador por vez:** uma trava impede que o agente e um programa do aluno usem os motores juntos.
4. **Limites:** velocidade máxima e duração máxima de cada comando, definidas no Rover, não no cliente.
5. **`stop` tem prioridade** e funciona mesmo que outra pessoa esteja conectada.
6. **Aviso de sensor:** com Lidar, `forward` recusa ou interrompe o movimento perto de um obstáculo.

### Área de trabalho

O Raspberry Pi OS atual usa Wayland e já traz o servidor `wayvnc`, ativado no `raspi-config`. Não vale a pena criar um protocolo próprio de tela: usamos o que já existe.

| Opção | Vantagem | Problema | Decisão |
|---|---|---|---|
| Abrir um cliente VNC instalado (TigerVNC) por um túnel SSH | simples | exige instalar outro programa | primeira versão |
| Mostrar a tela dentro do aplicativo com o [noVNC](https://github.com/novnc/noVNC) | tudo em uma janela, igual nos três sistemas | precisa de uma ponte entre WebSocket e VNC | versão final |
| Criar a captura de tela do zero | controle total | muito trabalho e pior desempenho | descartada |

**Risco a testar primeiro:** o noVNC e o `wayvnc` precisam concordar na autenticação, e isso não está garantido. O plano é o `wayvnc` atender só em um [socket local](https://man.archlinux.org/man/wayvnc.1.en), acessado pelo túnel SSH, que já autentica e criptografa. O socket deve ser legível apenas pelo usuário dono da sessão.

**Vídeo da câmera não é área de trabalho.** Para dirigir, o ideal é o agente enviar a imagem da câmera diretamente, mais leve do que a tela inteira.

### Etapas

| Etapa | Entrega | Tamanho | Pronto quando |
|---|---|---|---|
| B1. Agente | `rover agent`, protocolo documentado, trava, limites e homem-morto | M | testes automáticos mostram que as rodas param em até 1 s após perder o sinal, a conexão ou o processo do cliente |
| B2. Terminal | `connect`, `status`, `send`, `console`, `drive`, `stop`, `push` e `run` | M | uma pessoa sem conhecimento de SSH envia e executa um projeto só com o guia |
| B3. Tela | `desktop` com cliente VNC externo; protótipo com o noVNC | M | a tela abre do Windows, Linux e macOS sem porta VNC exposta na rede |
| B4. Janela | aplicativo com terminal, câmera, botões de direção, sensores e a tela remota | G | as mesmas ações do terminal funcionam na janela |
| B5. Guia | página na documentação e bloco "Acesso remoto" no RoverBoot | P | publicada |

### Riscos

| Risco | Como tratar |
|---|---|
| A rede da universidade pode impedir que computadores se enxerguem | testar cedo; alternativa: a Raspberry Pi criar a própria rede Wi-Fi |
| O terminal não informa quando uma tecla é solta | em `drive`, cada tecla vale por uma fração de segundo; segurar repete o comando. Teclas soltas de verdade, só na janela (B4) |
| Rover sem monitor pode não ter área de trabalho ativa | documentar o início automático da sessão e testar sem monitor |
| Senhas guardadas no computador | não guardar senhas: usar chaves SSH, com um assistente em `connect` |

---

## C. Simulador multiplataforma

### Ponto de partida

O simulador atual já faz boa parte do que se espera de um CoppeliaSim simples. A proposta é **evoluí-lo**, não recomeçar.

| Recurso | Hoje | Falta |
|---|---|---|
| Vista 3D, com objetos arrastáveis | sim | girar e mudar de tamanho com alças, desfazer, duplicar |
| Objetos | caixa, cilindro e bola | paredes, rampas, linhas no chão, marcadores e modelos importados |
| Cenas | salvar e abrir em JSON | desenhar pistas na tela, ver a lista de objetos |
| Tempo | pausar e desacelerar | avançar passo a passo, acelerar, gravar e repetir |
| Robô | um, com medidas em `rover.json` | escolher entre modelos e mudar a posição dos sensores |
| Sensores | câmera, Lidar de um ponto, giroscópio | Lidar de varredura, ultrassônico e encoders |
| Programação | editor, terminal e a RoverLib de verdade | gráficos dos sensores à escolha do aluno |
| Física | no plano, calculada em Python | rampas e quedas |
| Instalação | Python, Git e terminal | um instalador |

### O que fica de fora

Para continuar simples: braços robóticos, cinemática inversa, vários motores de física, linguagem própria de scripts, plugins e simulação de fluidos ou de peças deformáveis. Quem precisar disso deve usar o CoppeliaSim, o Gazebo ou o Webots.

### Tecnologia

| Opção | Vantagem | Problema |
|---|---|---|
| **1. Simulador atual em uma janela nativa ([pywebview](https://github.com/r0x0r/pywebview))** | reaproveita quase tudo; a equipe já conhece Python e JavaScript | cada sistema usa um navegador interno diferente |
| 2. [Tauri](https://v2.tauri.app/develop/sidecar) com o servidor Python embutido | bons instaladores e atualização automática | acrescenta Rust ao projeto |
| 3. Godot ou Unity | gráficos e editor prontos | reescrever tudo e refazer a ligação com a RoverLib |
| 4. Só no navegador (Pyodide) | nada para instalar | OpenCV, processos e tempo real são incertos |

**Recomendação: opção 1.** Se a janela nativa falhar em algum sistema, o aplicativo abre no navegador, como já faz hoje. A troca para o Tauri continua possível, porque a página e o servidor não mudam.

**Física:** manter a atual e separar o `Mundo` atrás de uma interface pequena (avançar no tempo, ler sensores, mover objetos). Só se rampas e quedas forem mesmo necessárias, avaliar o [MuJoCo](https://github.com/google-deepmind/mujoco), que tem licença Apache 2.0 e versões para os três sistemas.

### Etapas

| Etapa | Entrega | Tamanho | Pronto quando |
|---|---|---|---|
| C1. Protótipo do instalador | o simulador atual em uma janela, com Python e RoverLib incluídos | M | abre e executa um programa em um computador **sem Python**, no Windows, Linux e macOS |
| C2. Editor de cenas | lista de objetos, propriedades, alças, desfazer, duplicar, paredes e linhas | G | os seis cenários atuais podem ser refeitos só pela tela |
| C3. Robôs | arquivo por robô: medidas, modelo 3D e posição dos sensores; Rover 1.0 e SLAM 4×4 | M | trocar de robô não exige mudar código |
| C4. Tempo e dados | passo a passo, aceleração, gravação, gráficos e exportação em CSV | M | a mesma cena, com o mesmo programa e a mesma semente, dá resultado equivalente |
| C5. Sensores novos | Lidar de varredura, ultrassônico e encoders | M | os drivers da RoverLib funcionam sem mudança no programa do aluno |
| C6. Distribuição | instaladores gerados no CI e página para baixar | M | uma versão nova sai com uma tag no Git |
| C7. Ligação com o Rover | botão "Enviar ao Rover", usando o Rover Remoto | P | o mesmo projeto roda na tela e no robô |

C5 depende dos drivers da RoverLib (A3). C7 depende de B2.

### Riscos

| Risco | Como tratar |
|---|---|
| O programa do aluno roda em outro processo Python; um executável comum do PyInstaller não serve como esse Python | incluir um Python completo, como o [python-build-standalone](https://docs.astral.sh/python-build-standalone/); é o que C1 precisa provar |
| O aluno quer instalar mais bibliotecas | cada projeto com o seu ambiente virtual, criado pelo aplicativo |
| O 3D pode não funcionar na janela nativa do Linux | testar em C1; usar o navegador como alternativa |
| Windows e macOS alertam sobre aplicativos sem assinatura | decidir em C6 se vale pagar pelos certificados; até lá, explicar no guia |
| Instalador grande, por causa do OpenCV e do Python | medir em C1 e deixar YOLO e PyTorch de fora |
| Simulador diferente do robô | comparar com o super teste a cada versão |

---

## Decisões pendentes

| Decisão | Sugestão |
|---|---|
| Onde fica o Rover Remoto? | repositório novo, `RoverRemote`, com o agente na RoverLib |
| O simulador sai do RoverWeb? | não agora; separar só se o aplicativo crescer |
| Quais sistemas atender primeiro? | os que os alunos usam: fazer um levantamento antes de C1 |
| Uma ou duas janelas? | dois aplicativos no começo, com o mesmo visual; C7 os liga |
| Quem cuida de cada parte? | definir uma pessoa responsável por B e outra por C |

## Começar por aqui

- [ ] Conferir a fiação e definir a pinagem (A1)
- [ ] Rodar `python superteste/main.py` no Rover (A1)
- [ ] Colocar os testes do simulador no CI, nos três sistemas (A2)
- [ ] Escrever o protocolo do `rover agent` e os testes de parada (B1)
- [ ] Testar o `wayvnc` por túnel SSH no Rover (B3)
- [ ] Abrir o simulador atual em uma janela em um Windows sem Python (C1)

## Referências

- [Novo Raspberry Pi OS, com o labwc](https://www.raspberrypi.com/news/a-new-release-of-raspberry-pi-os/)
- [Manual do wayvnc](https://man.archlinux.org/man/wayvnc.1.en) e [projeto](https://github.com/any1/wayvnc)
- [noVNC](https://github.com/novnc/noVNC)
- [pywebview](https://github.com/r0x0r/pywebview)
- [Tauri: incluir outros programas](https://v2.tauri.app/develop/sidecar)
- [python-build-standalone](https://docs.astral.sh/python-build-standalone/)
- [MuJoCo](https://github.com/google-deepmind/mujoco)
