# Testes controlados de melhoria do GP + QC

**Decisão.** Manter o GP + QC publicado.

## Desenvolvimento

- QC selecionado no painel: `previous`.
- Abertura + centro passou na trajetória fixa: não.
- A abertura + centro ficou na trajetória fixa, pois excedeu a margem de perda de abertura.
- Aquisição selecionada: `diversity`.

### Controle de qualidade

| Variante | Deriva aceita em 1,7 µm | Maior perda de retenção uniforme | Elegível |
|---|---:|---:|---|
| previous | 68.2% | 0.0 p.p. | Não |
| drift-aware | 20.9% | 24.6 p.p. | Não |
| voltage | 77.9% | 1.6 p.p. | Não |
| closure | 71.5% | 0.4 p.p. | Não |
| cycle_residual | 77.5% | 0.8 p.p. | Não |

### Descoberta com trajetórias fixas e aquisição livre

| Etapa | Política | AUC de abertura | AUC de centro | Artefatos aceitos por episódio |
|---|---|---:|---:|---:|
| novelty-fixed | combined | 0.2131 | 0.0188 | 0.73 |
| novelty-fixed | opening | 0.2456 | 0.0000 | 0.73 |
| acquisition | both | 0.2382 | 0.0000 | 0.98 |
| acquisition | diversity | 0.2532 | 0.0000 | 0.60 |
| acquisition | gp | 0.2456 | 0.0000 | 0.73 |
| acquisition | maximin | 0.1835 | 0.0000 | 1.03 |
| acquisition | quality_weighted | 0.2191 | 0.0000 | 0.80 |
| acquisition | ungated | 0.2742 | 0.0000 | 17.10 |

## Confirmação pareada no cenário misto

Comparação de `confirmed_candidate` com `published_gp_qc`. O intervalo reamostra sementes com o mesmo sorteio nos mapas.

| Métrica | Diferença média | IC 95% |
|---|---:|---:|
| AUC de abertura | +0.0026 | [-0.0257, +0.0302] |
| AUC de centro | -0.0009 | [-0.0027, +0.0000] |
| Fração descoberta aos 200 | +0.0155 | [-0.0476, +0.0802] |
| Artefatos aceitos por episódio | -0.1167 | [-0.3833, +0.1500] |

A confirmação usa sementes novas nas mesmas gravações de PTO. O perfil quick serve para verificar a execução.

## Transferência e processamento

Transferência PZT: 40 casos pareados em `external/`. A calibração usa somente os mapas de PTO.

| PZT com falhas mistas | AUC de abertura | AUC de centro | Artefatos aceitos por episódio |
|---|---:|---:|---:|
| confirmed_candidate | 0.2153 | 0.0000 | 9.65 |
| maximin | 0.1958 | 0.0000 | 9.35 |
| published_gp_qc | 0.1589 | 0.0000 | 10.00 |
| ungated | 0.2019 | 0.0000 | 20.40 |

| Processamento no replay | Mediana (ms) | P95 (ms) |
|---|---:|---:|
| confirmed_candidate | 2.47 | 3.67 |
| published_gp_qc | 2.43 | 3.66 |

A leitura de espectroscopia e o ajuste dos modelos ficam fora da medida de processamento.
