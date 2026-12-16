# Versão B · Transferência de PTO para PZT

O notebook [validacao_externa_pzt.ipynb](validacao_externa_pzt.ipynb) apresenta a validação em uma varredura pública independente dos mapas do simulador. A forma de onda e a resposta vêm do registro de Agar et al. A referência espacial usa os mapas derivados fornecidos pelos autores. [Artigo](https://doi.org/10.1038/s41467-019-12750-0) · [Dados, Zenodo 1482091](https://zenodo.org/records/1482091)

## Reproduzir

Em Python 3.12 e a partir da raiz extraída:

```powershell
python -m pip install -r requirements-lock.txt
python -m micnovelty external --download
jupyter notebook validacao_externa_pzt.ipynb
```

O comando baixa `Data.mat` e valida o MD5 publicado. Use `--input CAMINHO` sem `--download` para reaproveitar uma cópia local. O pacote inclui a decisão de política do benchmark em PTO, as curvas resumidas e as tabelas externas. O arquivo original de 91 MB fica fora da distribuição e pode ser recuperado do DOI.

Todo ajuste foi feito nos três mapas do simulador. A política congelada reduziu o número de artefatos injetados aceitos no cenário misto de PZT, mas não superou o maximin em descoberta nesse campo. As variantes de deriva passaram quase sempre. Existe só um ciclo por posição e nenhuma remedição real no protocolo externo. O desempenho observado é evidência de transferência para esse campo, com uma comparação por coordenadas e sem topografia como entrada.
