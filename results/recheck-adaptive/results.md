# Refinamento espectral de superpixels

Perfil recheck. 0 episódios de desenvolvimento e 720 episódios de teste, com 100 chamadas por episódio.

O algoritmo inicia na topografia e usa somente curvas solicitadas e aprovadas pelo QC. As máscaras usadas pelo avaliador ficam fora da aquisição. O protocolo registra a escolha antes do teste externo ao ajuste. As sementes de teste são novas, e as três imagens já haviam sido estudadas.

| Preset no teste | Variante escolhida no desenvolvimento | Passou pelos critérios de desenvolvimento |
|---|---|---|
| PTO_BEPS_1d3um | Watershed com sondagem | Sim |
| PTO_BEPS_1d7um | Watershed passivo, contraste 0,24 | Não, variante exploratória |
| PTO_BEPS_3um | SLICO + GP espectral, peso 0,75 | Sim |

## Cenário misto · teste com configuração congelada

| Política | AUC | Regiões ao final | Artefatos aceitos | Sondagens | Atualizações |
|---|---:|---:|---:|---:|---:|
| GP + QC | 0.166 | 26.7% | 0.38 | 0.00 | 0.00 |
| Blocos fixos | 0.149 | 25.4% | 0.45 | 0.00 | 0.00 |
| SLICO fixo | 0.162 | 25.6% | 0.38 | 0.00 | 0.00 |
| SLICO + textura | 0.170 | 29.6% | 0.47 | 0.00 | 0.00 |
| Watershed com sondagem | 0.169 | 29.0% | 0.45 | 6.15 | 2.55 |
| Adaptativo selecionado | 0.164 | 27.0% | 0.45 | 2.15 | 2.13 |

## Decisão

A variante escolhida não superou ao mesmo tempo GP + QC e SLICO fixo em AUC média sob o limite de artefatos do GP. O GP + QC permanece o padrão.

Atualizações de SLICO e divisões por watershed são operações diferentes. O CSV de chamadas registra os eventos e distingue sondagem, falha de qualidade e confirmação. A análise mede descoberta de referências de replay e ainda requer validação em espécimes novos.
