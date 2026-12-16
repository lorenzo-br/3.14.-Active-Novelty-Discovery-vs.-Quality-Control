# Roteiro do pitch em vídeo

**Microscopy Hackathon 3 · Desafio 3.14**

**Duração máxima de 3 minutos.** O roteiro tem sete slides e termina em **2 min 55 s**. Leia os blocos de **narração** e use as demais instruções para montar e gravar os slides.

[Baixar o kit com as sete imagens](submission/kit_video_hackathon.zip)

## Enquadramento

- Use slides **16:9** como imagem principal. Mantenha a câmera no **canto inferior direito**, com cerca de um quinto da largura da tela.
- Posicione as figuras nos três quartos esquerdos e coloque o título acima. No slide de resultados, verifique se a câmera deixa visíveis as barras, as unidades e os quatro números.
- Passe o slide no fim de cada bloco de fala. No slide 5, deixe o gráfico da esquerda em evidência até dizer “Nas mesmas duzentas medições”. Mantenha o último slide até concluir a narração.

## Slide 1 — Uma curva incomum merece atenção? · 0:00–0:21

**Imagem.** [Duas curvas do mesmo episódio](submission/visuais_roteiro/01_duas_curvas.png).

**Na tela.** Abra com a figura. Em tamanho menor, coloque “Microscopy Hackathon 3 · Desafio 3.14” acima do título. A curva verde, à esquerda, é uma candidata a novidade. À direita, a curva laranja tem saturação simulada, e a linha tracejada mostra o sinal original naquele mesmo ponto. Preserve as legendas que distinguem os dois painéis.

**Narração**

> Um microscópio autônomo acaba de medir uma curva incomum. À esquerda, vemos uma resposta candidata a novidade. À direita, uma falha simulada de saturação. As duas chamam atenção. A decisão é onde vale a pena medir em seguida.

## Slide 2 — Cada chamada mede um ponto · 0:21–0:44

**Imagem.** [Topografia e pontos medidos até as chamadas 12 e 50](submission/visuais_roteiro/02_pontos_medidos.png).

**Na tela.** Mostre os dois mapas lado a lado. Aponte primeiro para os círculos amarelos, que marcam as 12 posições iniciais, e depois para os pontos verdes, que mostram a progressão até a chamada 50. Mostre **200 chamadas por episódio** quando mencionar o orçamento experimental. O mapa da direita ilustra a progressão, e o resultado final virá no slide 5.

**Narração**

> Começamos com um mapa da superfície. A ponta mede a resposta à tensão em doze pontos espalhados pelo campo. A partir daí, cada curva orienta a escolha do próximo ponto. Comparamos as políticas com um orçamento experimental de duzentas medições por episódio.

## Slide 3 — Da leitura ao próximo ponto · 0:44–1:18

**Imagem.** [Fluxograma da política escolhida](submission/visuais_roteiro/03_decisao.png).

**Na tela.** Percorra o diagrama da esquerda para a direita. Ao falar de artefatos e leituras inconclusivas, aponte para o caminho inferior. Volte ao caminho de cima para mostrar que as curvas aprovadas passam pela análise de raridade e atualizam o processo gaussiano. Destaque a caixa **Próximo ponto** ao mencionar a raridade prevista e a incerteza. A legenda identifica o kernel Matérn 5/2.

**Narração**

> Primeiro, buscamos sinais de falha, como picos e saturação. Artefatos e leituras inconclusivas ficam fora do modelo. Se a curva passa, a abertura do ciclo ajuda a identificar candidatas a novidade. As curvas aprovadas atualizam um processo gaussiano, que usa a topografia para escolher onde medir com base na raridade prevista e na incerteza. Parte das chamadas é reservada para cobrir áreas pouco exploradas.

## Slide 4 — Como avaliamos as descobertas · 1:18–1:40

**Imagem.** [Uma rodada de treino e teste com três mapas de PTO](submission/visuais_roteiro/04_validacao.png).

**Na tela.** Mostre os dois mapas de treino à esquerda e o mapa reservado à direita. Ao dizer “no terceiro”, aponte para a moldura verde. A figura mostra uma rodada. Nos testes seguintes, os mapas alternam de papel. As regiões de referência ficam com o avaliador, que as consulta depois das decisões do agente.

**Narração**

> Usamos três mapas de titanato de chumbo do simulador. Treinamos em dois e testamos no terceiro, alternando o mapa reservado. Injetamos falhas conhecidas para ver quantas passavam pelo filtro. O avaliador conta cada região de referência na primeira indicação correta.

## Slide 5 — Cerca de 96% menos artefatos aceitos · 1:40–2:13

**Imagem.** [Comparação lado a lado após 200 chamadas](submission/visuais_roteiro/05_resultados.png).

**Na tela.** Comece pelo painel esquerdo. **17,10** e **0,73** são médias de artefatos aceitos **por episódio**. Ao dizer “Nas mesmas duzentas medições”, passe ao painel direito. **41,2%** e **39,3%** são frações das regiões de referência descobertas. Em ambos os painéis, cinza indica o GP sem controle de qualidade e verde indica a política escolhida.

**Narração**

> Com falhas mistas, a média de artefatos aceitos caiu de dezessete vírgula um para zero vírgula setenta e três por episódio. São cerca de noventa e seis por cento menos artefatos aceitos. Nas mesmas duzentas medições, o agente encontrou trinta e nove vírgula três por cento das regiões de referência, frente a quarenta e um vírgula dois por cento sem o filtro.

## Slide 6 — Quanto custa chegar a quase 100%? · 2:13–2:40

**Imagem.** [Curva de descoberta a 50, 100 e 200 chamadas e no replay estendido](submission/visuais_roteiro/06_tradeoff_cobertura.png).

**Na tela.** Mostre primeiro o zoom à esquerda. As primeiras **50 chamadas** descobriram **17,7%** das regiões em média. Com **100**, a média foi **27,2%** e, com **200**, **39,3%**. Depois, aponte para o último degrau à direita. O ganho final elevou a média a **99,48% na chamada 6.139**, um horizonte **30,7 vezes** maior que 200 chamadas. São os mesmos 60 episódios de falhas mistas, com a mesma política GP + QC do slide anterior.

**Narração**

> Com cinquenta chamadas, descobrimos em média dezoito por cento das regiões. Com cem, vinte e sete. A média final chegou a noventa e nove vírgula quarenta e oito por cento. O último ganho veio depois de mais de seis mil chamadas, mais de trinta vezes o orçamento de duzentas.

## Slide 7 — Uma política que pode ser reproduzida · 2:40–2:55

**Imagem.** [Uma execução de 200 medições no simulador](submission/visuais_roteiro/07_execucao.png).

**Na tela.** Deixe visíveis os pontos medidos e os círculos que marcam a primeira indicação correta de cada região nesse episódio. Use a figura como exemplo de uma trajetória, separada dos resultados médios do slide anterior. Coloque o link do repositório na descrição do vídeo ou em uma área legível do slide. [Repositório da solução](https://github.com/lorenzo-br/3.14.-Active-Novelty-Discovery-vs.-Quality-Control)

**Narração**

> O notebook reproduz as decisões do agente no simulador. O código e os registros estão no repositório. O próximo passo é confirmar as indicações em novas amostras.

## Conferência antes de gravar

- **Tempo.** Faça um ensaio com as trocas de slide e cronometre da primeira à última palavra. Reserve tempo para a abertura e a pausa entre os dois gráficos de resultados.
- **Orçamento.** Diga “orçamento experimental de 200 chamadas por episódio”. O valor foi escolhido para o benchmark. [Configuração da avaliação](micnovelty/benchmark.py)
- **Unidades.** No cenário misto, com 60 episódios por política, o controle de qualidade reduziu em **95,7%** a média de artefatos aceitos. A descoberta final caiu **1,9 ponto percentual**, de 41,2% para 39,3%. [Tabela do benchmark](results/full-revision/results.md) · [Resultados por episódio](results/full-revision/episodes.csv)
- **Replay estendido.** Dos 60 episódios, **58 chegaram a 100%**. Nos outros dois, ao menos uma região ficou sem leitura elegível com a regra de uma medição por ponto. A chamada 6.139 marca o último ganho da curva média entre os episódios. Cada execução encerra quando completa a descoberta ou alcança sua cobertura máxima demonstrada. Esse ponto de parada é medido retrospectivamente com as regiões de referência. [Relatório de cobertura](results/coverage-cost/results.md) · [Custos por episódio](results/coverage-cost/episodes.csv)
- **Alcance.** As descobertas referem-se às regiões de referência do simulador. A confirmação física exige novas amostras. As duas curvas da abertura correspondem às chamadas 81 e 68 de um episódio auditado. [Exemplos das curvas](results/full-revision/demo_cases.csv) · [Notebook executado](novelty_vs_quality_control.ipynb)

## Regenerar a figura do slide 6

Ajuste o título, as cores, os eixos ou as anotações em [coverage_cost_report.py](micnovelty/coverage_cost_report.py). A função lê a [curva média](results/coverage-cost/mean_curve.csv) e o [manifesto da execução](results/coverage-cost/manifest.json). Esses dois arquivos bastam para editar a figura sem repetir o replay.

Na raiz do projeto, use o ambiente com as versões de `requirements-lock.txt`.

```powershell
.\.venv\Scripts\python.exe -m micnovelty coverage-cost --report-only
```

O PNG é gerado em [results/coverage-cost/tradeoff_cobertura.png](results/coverage-cost/tradeoff_cobertura.png). Depois de revisar a nova versão, copie-a para [submission/visuais_roteiro/06_tradeoff_cobertura.png](submission/visuais_roteiro/06_tradeoff_cobertura.png), que é a imagem usada no slide.
