# Comparação de kernels do GP

1152 episódios de teste, 200 chamadas por episódio. GP + QC e SLICO com textura usam o mesmo QC e orçamento.

| Cenário | Estrutura | Kernel | Papel | AUC | Regiões ao final | Artefatos aceitos |
|---|---|---|---|---:|---:|---:|
| Falhas mistas | GP + QC | m52_default | Original | 0.244 | 38.2% | 0.82 |
| Falhas mistas | GP + QC | rbf_short | Selecionado | 0.245 | 39.6% | 0.65 |
| Falhas mistas | SLICO + textura + GP + QC | m52_default | Original | 0.241 | 36.7% | 0.92 |
| Falhas mistas | SLICO + textura + GP + QC | rbf_long | Selecionado | 0.227 | 34.0% | 0.88 |
| Replay sem injeção | GP + QC | m52_default | Original | 0.253 | 37.7% | 0.00 |
| Replay sem injeção | GP + QC | rbf_short | Selecionado | 0.230 | 37.0% | 0.00 |
| Replay sem injeção | SLICO + textura + GP + QC | m52_default | Original | 0.246 | 39.7% | 0.00 |
| Replay sem injeção | SLICO + textura + GP + QC | rbf_long | Selecionado | 0.247 | 35.7% | 0.00 |
| Deriva em degrau | GP + QC | m52_default | Original | 0.236 | 38.5% | 17.22 |
| Deriva em degrau | GP + QC | rbf_short | Selecionado | 0.209 | 34.6% | 17.44 |
| Deriva em degrau | SLICO + textura + GP + QC | m52_default | Original | 0.227 | 36.0% | 17.36 |
| Deriva em degrau | SLICO + textura + GP + QC | rbf_long | Selecionado | 0.246 | 35.4% | 17.03 |
| Deriva suave | GP + QC | m52_default | Original | 0.226 | 34.0% | 18.97 |
| Deriva suave | GP + QC | rbf_short | Selecionado | 0.235 | 36.8% | 17.14 |
| Deriva suave | SLICO + textura + GP + QC | m52_default | Original | 0.244 | 36.8% | 18.19 |
| Deriva suave | SLICO + textura + GP + QC | rbf_long | Selecionado | 0.230 | 33.2% | 17.90 |

A seleção usou sementes de desenvolvimento. As estimativas de teste se aplicam aos três mapas de PTO estudados. Os intervalos no CSV usam reamostragem de sementes pareadas.
