# Refinamento espectral de superpixels

Perfil quick. 36 episódios de desenvolvimento e 6 episódios de teste, com 48 chamadas por episódio.

O algoritmo inicia na topografia e usa somente curvas solicitadas e aprovadas pelo QC. As máscaras usadas pelo avaliador ficam fora da aquisição. O protocolo registra a escolha antes do teste externo ao ajuste. As sementes de teste são novas, e as três imagens já haviam sido estudadas.

| Preset no teste | Variante escolhida no desenvolvimento | Passou pelos critérios de desenvolvimento |
|---|---|---|
| PTO_BEPS_1d3um | SLICO + GP espectral, peso 0,30 | Sim |

## Cenário misto · teste com configuração congelada

| Política | AUC | Regiões ao final | Artefatos aceitos | Sondagens | Atualizações |
|---|---:|---:|---:|---:|---:|
| GP + QC | 0.250 | 50.0% | 1.00 | 0.00 | 0.00 |
| Blocos fixos | 0.094 | 50.0% | 1.00 | 0.00 | 0.00 |
| SLICO fixo | 0.000 | 0.0% | 0.00 | 0.00 | 0.00 |
| SLICO + textura | 0.000 | 0.0% | 1.00 | 0.00 | 0.00 |
| Watershed com sondagem | 0.000 | 0.0% | 0.00 | 6.00 | 0.00 |
| Adaptativo selecionado | 0.000 | 0.0% | 0.00 | 0.00 | 1.00 |

## Decisão

A variante escolhida não superou ao mesmo tempo GP + QC e SLICO fixo em AUC média sob o limite de artefatos do GP. O GP + QC permanece o padrão.

Atualizações de SLICO e divisões por watershed são operações diferentes. O CSV de chamadas registra os eventos e distingue sondagem, falha de qualidade e confirmação. A análise mede descoberta de referências de replay e ainda requer validação em espécimes novos.
