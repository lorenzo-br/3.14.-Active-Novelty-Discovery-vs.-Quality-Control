# Active Novelty Discovery vs. Quality Control

Um agente escolhe onde medir curvas BEPS, separa indícios de raridade dos indícios de falha e decide se outra leitura no mesmo ponto compensa. O estudo usa as gravações de PbTiO₃ incluídas em MExpSimu 0.1.1. O resultado mede a detecção de **regiões candidatas** no replay. A identificação de um mecanismo físico exige evidência independente.

O [notebook original do MExpSimu](https://github.com/yongtaoliu/notebooks/blob/main/mexpsimu_quickstart.ipynb) descreve o acesso às gravações usadas pelo desafio.

## Reproduzir

No workspace, com Python 3.12 no ambiente `mexpsimu`:

```powershell
conda activate mexpsimu
python -m pip install -r requirements-lock.txt
python -m pip check
python -m ipykernel install --sys-prefix --name mexpsimu --display-name "Python (mexpsimu)"
python -m unittest discover -s tests -v
python -m micnovelty benchmark --profile quick
python -m micnovelty benchmark --profile full --workers 4
python -m micnovelty benchmark --profile full --revision --workers 4
jupyter notebook novelty_vs_quality_control.ipynb
```

Para criar um ambiente Conda novo, use `conda create -n mexpsimu python=3.12 pip`. Ao executar o notebook, o agente **GP + QC com Matérn 5/2** faz 200 chamadas em cada um dos três mapas do simulador, com uma semente fixa e sem remedição. O notebook confere as posições e decisões com o registro do benchmark principal. O comando `benchmark --profile full --revision` regenera os 2.700 episódios de avaliação. Rode os comandos a partir da raiz e ajuste `--workers` à máquina. No Jupyter aberto por outro ambiente, selecione o kernel `mexpsimu`.

## Material de apresentação

- [Notebook executado](novelty_vs_quality_control.ipynb)
- [ZIP de entrega](submission/microscopy_314_entrega.zip)
- [Resumo técnico de duas páginas](submission/research_summary.pdf)
- [Vídeo em inglês com narração e faixa de legendas](submission/presentation.mp4)
- [Transcrição da apresentação](submission/pitch_transcript.md)

O ZIP de entrega inclui os logs de chamadas do benchmark principal e os resultados resumidos dos estudos de refinamento, cobertura e kernels. Os comandos de cada estudo permitem regenerar os logs complementares.

Para regenerar o resumo, execute `python -m scripts.build_submission --results results/full-revision`. No Windows, `scripts/build_video.ps1` usa o FFmpeg e a voz local Microsoft Zira para gerar o vídeo, a transcrição e as legendas. Os artefatos de benchmark e o notebook funcionam sem essas ferramentas de vídeo.

## Versão A · Revisão com MExpSimu

O perfil `--revision` escreve em `results/full-revision/` e mantém o benchmark original disponível. A revisão mede as etapas entre chegar a uma região, obter uma leitura sem injeção, retê-la no controle de qualidade e fazer a primeira nomeação válida. Também avalia uma referência secundária de centro de comutação, dois tipos de deriva fora do treino e a penalização perto de regiões já indicadas. Todas as políticas são comparadas com as mesmas sementes e o mesmo limite total de chamadas.

Consulte `selection.json` para os critérios e a política selecionada. Os intervalos por preset em `paired_differences.csv` medem variação das sementes. A versão principal usa os três mapas já estudados, portanto sementes novas não equivalem a amostras independentes. `demo_cases.csv` identifica as leituras reais do replay mostradas no vídeo.

## Versão B · Validação em dados públicos

```powershell
python -m micnovelty external --download
jupyter notebook validacao_externa_pzt.ipynb
```

A extensão é distribuída no pacote público complementar, com o notebook próprio. Ela baixa `Data.mat` (91 MB) de [Agar et al., Zenodo 1482091](https://zenodo.org/records/1482091) e confere o MD5 publicado. Para reaproveitar um arquivo local, passe o caminho por `--input` sem `--download`. Os resultados, que incluem o protocolo, o hash dos modelos antes da abertura da base e as métricas, ficam em `results/external/`. O dataset não precisa ser baixado para reproduzir a versão A.

A varredura PZT 60 × 60 tem um ciclo registrado por ponto. O agente recebe coordenadas e curvas solicitadas, pois a documentação disponível não estabelece uma topografia co-registrada para servir como entrada nesta avaliação. As referências de abertura e de centro vêm dos mapas fornecidos pelos autores. As falhas do painel são injetadas. A base pública permite testar transferência para outro material e protocolo, com as limitações próprias de uma única varredura e sem remedições reais.

## Como ler os resultados

| Arquivo em `results/full/` | Conteúdo |
|---|---|
| `manifest.json` | Configuração, sementes, versões, hashes dos presets, limiares e seleção de modelo por rodada |
| `calls.csv.gz` e `episodes.csv` | Cada aquisição e cada episódio, com orçamento, decisão e rótulos juntados após a execução |
| `paired_differences.csv` | Diferenças entre políticas para a mesma combinação de preset, cenário e semente |
| `matched_readings.csv.gz` e `quality_metrics.csv` | Painel contrafactual de leituras sob a mesma posição, métricas por família de artefato |
| `results.md`, `discovery.png`, `tradeoff.png`, `trajectory.png` | Tabelas e figuras geradas a partir dos logs |

Artefatos conhecidos são perturbações injetadas. Uma curva do replay sem injeção pode conter falhas preexistentes. O ensaio de remedição simula pequenas variações de fundo e falhas persistentes, pois a reprodução original devolve a mesma curva para o mesmo pixel. Cada chamada custa uma unidade, incluindo repetições. O experimento não tem medidas reais de tempo, movimento ou recuperação do instrumento.

A área sob a curva de descoberta é a média da fração acumulada de regiões descobertas depois de cada chamada, incluindo o aquecimento. Conta uma região quando o agente nomeia um pixel pertencente a ela a partir de uma leitura sem injeção. O mapa de regiões usa abertura integral normalizada, persistência entre ciclos e conectividade espacial. Os escores do agente vêm de descritores pontuais de forma e qualidade. O modo primário recebe topografia e espectros adquiridos. A ablação com `image2` tem acesso adicional à média espectroscópica por pixel. Uma melhora nessa ablação não é evidência de que a topografia sozinha localiza uma resposta rara.

Não use as rodadas retidas para escolher novos hiperparâmetros e reportar a mesma tabela como confirmação. As sementes repetem exposição a falhas e trajetórias dentro dos mesmos mapas. Os intervalos pareados descrevem essa variabilidade dentro de cada preset.

## Análise exploratória focada na abertura

Após ver que a raridade genérica não produziu descobertas em dois presets, testamos um objetivo alinhado ao fenômeno de interesse. Ele usa a média da abertura em três tensões pré-definidas de cada curva adquirida. Os escores são calibrados nos presets de desenvolvimento. A abertura integrada e o mapa completo continuam reservados ao avaliador. Como o diagnóstico que motivou essa análise veio dos mesmos mapas, ela é exploratória.

```powershell
python -m micnovelty benchmark --profile full --objective opening --workers 4
```

Os arquivos desse estudo ficam em `results/full-opening/`. Os resultados da hipótese original ficam em `results/full/`.

## Estudo de aquisição com superpixels

```powershell
python -m micnovelty superpixels --profile quick
python -m micnovelty superpixels --profile full --workers 4
python -m micnovelty superpixels --profile coverage --workers 4
python -m micnovelty superpixels --profile checks --workers 4
```

O SLICO usa somente a topografia antes das leituras. Entre os candidatos da etapa, o GP escolhe o pixel mais promissor de cada grupo e o ranqueamento reduz a prioridade dos grupos que já consumiram mais chamadas. A cobertura periódica por maximin continua ativa. O experimento compara onze políticas, incluindo GP sem grupos, maximin, blocos regulares, SLICO com três escalas, sorteio do pixel dentro do grupo escolhido e ações de verificação isoladas e combinadas.

Uma leitura rara com boa qualidade pode motivar uma leitura de **outro pixel no mesmo grupo**. Uma leitura rara pode motivar **repetição no mesmo pixel**, inclusive quando o controle de qualidade classificou a primeira leitura como inconclusiva. Cada ação consome uma chamada e fica vinculada à leitura de origem no log. A comparação usa a diferença RMS entre as curvas dividida pela amplitude robusta. Os limiares de 0,15 para repetição e 0,25 para vizinho classificam a evidência registrada. As trajetórias também são analisadas com limiares alternativos, sem ajustar a aquisição pelo conjunto de teste.

Os resultados e as figuras ficam em `results/full-superpixels/`. Consulte `segment_diagnostics.csv` para a heterogeneidade espectral dentro e entre grupos, `followups.csv` para os resultados de cada verificação, `confirmation_sensitivity.csv` para a sensibilidade aos limiares e `paired_differences.csv` para os efeitos por preset e cenário. O conjunto de dados de PZT externo carece de uma topografia co-registrada identificada para esse teste. O replay mede repetição simulada da leitura e a coerência espacial observada na gravação. [SLICO](https://www.epfl.ch/labs/ivrl/research/slic-superpixels/) · [GP-UCB](https://arxiv.org/abs/0912.3995)

O perfil `coverage` é uma análise exploratória posterior. Ele avalia, em novas sementes dos mesmos mapas, uma penalidade de cobertura mais leve e uma variante em que os grupos são consultados apenas nas chamadas de cobertura. Os resultados ficam em `results/coverage-superpixels/`.

O perfil `checks` cruza a estratégia de cobertura por grupos com as ações de medir um vizinho e remedir, isoladas e combinadas. Ele usa um terceiro conjunto de sementes nos cenários de falhas mistas e deriva retida. As evidências desse teste ficam em `results/checks-superpixels/`.

## Refinar os superpixels com espectros adquiridos

```powershell
python -m micnovelty adaptive --profile quick
python -m micnovelty adaptive --profile full --workers 4
python -m micnovelty adaptive --profile recheck --workers 4
```

O estudo usa as mesmas gravações de PTO e o mesmo controle de qualidade das referências. Duas famílias usam informação espectral. O **SLICO com posterior do GP** acrescenta à topografia a raridade prevista a partir das curvas aceitas. A influência desse canal diminui onde o GP está incerto. O **watershed local** só subdivide um grupo quando duas curvas aceitas divergem e uma terceira, também aceita, sustenta um dos padrões. A terceira leitura pode vir da exploração regular ou de uma **sondagem em outro pixel** perto da transição. O histórico de chamadas é reaproveitado quando as fronteiras mudam.

Em cada rodada, dois presets determinam a variante e o terceiro permanece fora da escolha e do ajuste. O arquivo `results/full-adaptive/locked_protocol.json` é escrito antes dos episódios de teste. A revalidação reaproveita as mesmas decisões a partir do protocolo congelado, com sementes novas, **100 chamadas** e deriva suave. Os CSVs de episódios, deltas, decisões e resultados por preset saem em `results/full-adaptive/` e `results/recheck-adaptive/`. Os intervalos descrevem variação entre sementes nos mapas já estudados. [Watershed com marcadores](https://scikit-image.org/docs/stable/api/skimage.segmentation.html#skimage.segmentation.watershed)

No cenário misto, o refinamento adaptativo ficou abaixo de GP + QC em AUC média nos dois orçamentos e aceitou mais artefatos por episódio. SLICO com altura, gradiente e rugosidade obteve as melhores médias de AUC e de descoberta ao final nesse cenário, com um pequeno aumento de artefatos aceitos. O resultado depende do tipo de falha. O apêndice do notebook mostra a comparação e mantém GP + QC como padrão. [Teste com 200 chamadas](results/full-adaptive/results.md) · [Revalidação com 100 chamadas](results/recheck-adaptive/results.md)

## Seleção do kernel do GP

```powershell
python -m micnovelty kernels --profile quick
python -m micnovelty kernels --profile full --workers 8
python -m micnovelty kernels --profile recheck --workers 8
jupyter notebook comparacao_kernels_gp.ipynb
```

O estudo testou 22 configurações em GP + QC e em SLICO com altura, gradiente e rugosidade + GP + QC. O melhor candidato de desenvolvimento foi RBF curto para GP + QC e RBF longo para SLICO. A etapa de teste das duas escolhas usou 200 chamadas e a revalidação 100, com sementes distintas. A configuração recomendada para a entrega é **GP + QC com Matérn 5/2 na escala original**, e Matérn 5/2 também ficou como opção para o SLICO. O notebook explica os limites de promoção e como usar o kernel registrado em `recommendation.json`. [Notebook executado](comparacao_kernels_gp.ipynb) · [Teste](results/full-kernels/results.md) · [Revalidação](results/recheck-kernels/results.md)

## Testes controlados de melhoria

Use o ambiente fixado em `requirements-lock.txt` para avaliar features de qualidade, novidade por centro de chaveamento e mudanças na aquisição.

```powershell
.\.venv\Scripts\python.exe -m micnovelty improvement-tests --profile quick --workers 4
.\.venv\Scripts\python.exe -m micnovelty improvement-tests --workers 8
```

O estudo confere as gravações, as máscaras e as decisões do controle publicado. A seleção usa as sementes registradas do benchmark. A confirmação usa outras 20 sementes nas mesmas gravações, com o candidato já congelado. Os resultados ficam em [results/improvement-tests](results/improvement-tests/). Para repetir a execução, passe `--output` apontando para uma pasta vazia. O PZT `Loopdata_mixed` é avaliado separadamente, com calibração somente em PTO. Os tempos registrados medem processamento do agente no replay e excluem a chamada de espectroscopia.

## Referência da validação externa

- [Agar et al. · Revealing ferroelectric switching character using deep recurrent neural networks](https://doi.org/10.1038/s41467-019-12750-0).

## Referências

- [MExpSimu e dados incluídos](https://pypi.org/project/mexpsimu/).
- [Chowdhury et al. · Quality-controlled active learning via Gaussian processes](https://doi.org/10.1038/s41524-026-02248-x).
- [Ziatdinov et al. · Bayesian active learning for scanning probe microscopy](https://doi.org/10.1021/acsnano.2c05303).
- [Binois et al. · Replication or exploration?](https://arxiv.org/abs/1710.03206).
