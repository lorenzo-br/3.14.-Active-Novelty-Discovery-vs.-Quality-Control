# Custo para completar a descoberta

Extensão da política GP + QC com Matérn 5/2 nos mesmos 60 episódios de falhas mistas do benchmark principal. O custo conta chamadas de espectroscopia por episódio.

| Chamadas disponíveis por episódio | Descoberta média |
|---:|---:|
| 50 | 17,66% |
| 100 | 27,18% |
| 200 | 39,29% |
| 6.139 | 99,48% |

**58 de 60** episódios chegaram a 100%. O último ganho da curva média ocorreu na chamada **6.139**, um horizonte **30,7 vezes** maior que 200. Esse horizonte indica a chamada em que apareceu o último ganho entre os episódios. Cada execução encerra quando completa a descoberta ou atinge a cobertura máxima demonstrada.

O avaliador verifica as regiões de referência com um replay separado para determinar se há alguma leitura elegível dentro de cada região. Como esta política não remede, uma região sem leituras elegíveis nesse cenário não pode contar como descoberta. Após o encerramento de um episódio, sua fração final permanece no cálculo da média. Essa regra de parada usa a referência apenas na avaliação retrospectiva.

Para redesenhar a figura com os dados salvos, rode `python -m micnovelty coverage-cost --report-only`. Para repetir o replay, rode `python -m micnovelty coverage-cost --workers 8` no ambiente do benchmark.

Um caso que completou após 200 chamadas foi `PTO_BEPS_3um`, semente 4145. Essa execução encontrou as 6 regiões em 2.270 chamadas. A seleção usa a mediana inferior dos episódios completos que exigiram mais de 200 chamadas.
