# Comparação de kernels do GP

864 episódios de teste, 100 chamadas por episódio. GP + QC e SLICO com textura usam o mesmo QC e orçamento.

| Cenário | Estrutura | Kernel | Papel | AUC | Regiões ao final | Artefatos aceitos |
|---|---|---|---|---:|---:|---:|
| Falhas mistas | GP + QC | m52_default | Original | 0.162 | 27.4% | 0.42 |
| Falhas mistas | GP + QC | rbf_short | Selecionado | 0.171 | 28.6% | 0.36 |
| Falhas mistas | SLICO + textura + GP + QC | m52_default | Original | 0.163 | 28.3% | 0.29 |
| Falhas mistas | SLICO + textura + GP + QC | rbf_long | Selecionado | 0.176 | 27.8% | 0.28 |
| Replay sem injeção | GP + QC | m52_default | Original | 0.165 | 27.5% | 0.00 |
| Replay sem injeção | GP + QC | rbf_short | Selecionado | 0.158 | 28.4% | 0.00 |
| Replay sem injeção | SLICO + textura + GP + QC | m52_default | Original | 0.180 | 29.6% | 0.00 |
| Replay sem injeção | SLICO + textura + GP + QC | rbf_long | Selecionado | 0.182 | 29.4% | 0.00 |
| Deriva linear | GP + QC | m52_default | Original | 0.157 | 25.6% | 8.31 |
| Deriva linear | GP + QC | rbf_short | Selecionado | 0.150 | 26.3% | 8.57 |
| Deriva linear | SLICO + textura + GP + QC | m52_default | Original | 0.169 | 28.0% | 8.72 |
| Deriva linear | SLICO + textura + GP + QC | rbf_long | Selecionado | 0.181 | 28.7% | 8.39 |

A seleção usou sementes de desenvolvimento. As estimativas de teste se aplicam aos três mapas de PTO estudados. Os intervalos no CSV usam reamostragem de sementes pareadas.
