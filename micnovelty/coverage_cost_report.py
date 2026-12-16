"""Render the short and extended horizons of the same discovery curve."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, PercentFormatter
import numpy as np

from .report import read_csv


def _br_number(value, digits=0):
    return f"{value:,.{digits}f}".translate(str.maketrans(",.", ".,"))


def make_coverage_cost_report(output):
    output = Path(output)
    manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
    values = np.array([float(row["mean_fraction"]) for row in read_csv(output / "mean_curve.csv")])
    finish = manifest["last_observed"]
    stop = float(values[finish])
    assert np.all(np.diff(values) >= 0) and np.all(values[finish:] == stop)
    checkpoints = (50, 100, 200)
    assert all(np.isclose(values[k], manifest["mean_fraction"][str(k)]) for k in checkpoints)

    ink, muted, teal, grid, pale = "#142639", "#475b6f", "#007965", "#dce5eb", "#e7f5ef"
    with plt.rc_context({"font.family": "DejaVu Sans", "font.size": 14, "text.color": ink,
                         "axes.labelcolor": ink, "axes.titlecolor": ink, "axes.titleweight": "bold",
                         "xtick.color": muted, "ytick.color": muted, "axes.edgecolor": muted}):
        fig, (left, right) = plt.subplots(1, 2, figsize=(12, 6.25), dpi=160, sharey=True)
        fig.subplots_adjust(left=.105, right=.966, top=.80, bottom=.225, wspace=.23)
        fig.text(.052, .927, "Quanto custa chegar a quase 100%?", fontsize=22, weight="bold")
        left.set_title("Até 200 chamadas", loc="left", fontsize=18, pad=13)
        right.set_title("Replay estendido", loc="left", fontsize=18, pad=13)
        left.set_ylabel("Regiões de referência descobertas", labelpad=10)
        for ax in (left, right):
            ax.set_ylim(0, 106)
            ax.set_yticks([0, 25, 50, 75, 100])
            ax.yaxis.set_major_formatter(PercentFormatter(xmax=100, decimals=0))
            ax.set_xlabel("Chamadas por episódio", labelpad=9)
            ax.grid(axis="y", color=grid, lw=.85)
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            ax.tick_params(labelsize=13)

        short_end = checkpoints[-1]
        left.step(np.arange(short_end + 1), values[:short_end + 1] * 100, where="post", color=teal, lw=2.6)
        left.set_xlim(0, short_end * 1.08)
        left.set_xticks([0, 50, 100, 150, 200])
        for call in checkpoints:
            percentage = values[call] * 100
            left.plot(call, percentage, "o", ms=7.5, color=teal, mec="white", mew=1.2, zorder=4)
            left.annotate(f"{_br_number(percentage, 1)}%", (call, percentage), xytext=(0, 12),
                          textcoords="offset points", ha="center", color=teal, fontsize=14, weight="bold")

        right.axvspan(short_end, finish, color=pale, lw=0)
        right.step(np.arange(finish + 1), values[:finish + 1] * 100, where="post", color=teal, lw=2.6)
        right.set_xlim(0, finish * 1.09)
        spacing = max(500, round(finish / 3 / 500) * 500)
        right.set_xticks([0, spacing, 2 * spacing, finish])
        right.xaxis.set_major_formatter(FuncFormatter(lambda n, _: _br_number(n)))
        right.plot(finish, stop * 100, "o", ms=7.5, color=teal, mec="white", mew=1.2, zorder=4)
        right.annotate(f"{_br_number(stop * 100, 2)}% na chamada {_br_number(finish)}",
                       (finish, stop * 100), xytext=(-10, -46), textcoords="offset points",
                       ha="right", color=teal, fontsize=14, weight="bold",
                       arrowprops={"arrowstyle": "-", "color": teal, "lw": 1.2,
                                   "shrinkA": 5, "shrinkB": 6})
        right.text(.96, .48, f"{_br_number(finish / short_end, 1)}×",
                   transform=right.transAxes, fontsize=23, weight="bold", color=teal, ha="right")
        right.text(.96, .414, "o orçamento de 200 chamadas", transform=right.transAxes,
                   fontsize=12.5, color=muted, ha="right")

        fig.text(.055, .092, f"Média dos mesmos {manifest['episodes']} episódios com falhas mistas. "
                 f"{manifest['complete']} chegaram a 100%.", fontsize=12.5, color=ink)
        fig.text(.055, .045, "Cada região conta uma vez. Episódios encerrados mantêm sua cobertura final.",
                 fontsize=11.5, color=muted)
        fig.savefig(output / "tradeoff_cobertura.png", dpi=160)
        plt.close(fig)

    report = ["# Custo para completar a descoberta", "",
              "Extensão da política GP + QC com Matérn 5/2 nos mesmos 60 episódios de falhas mistas "
              "do benchmark principal. O custo conta chamadas de espectroscopia por episódio.", "",
              "| Chamadas disponíveis por episódio | Descoberta média |", "|---:|---:|"]
    for call in (*checkpoints, finish):
        report.append(f"| {_br_number(call)} | {_br_number(values[call] * 100, 2)}% |")
    report.extend(["", f"**{manifest['complete']} de {manifest['episodes']}** episódios chegaram a 100%. "
                   f"O último ganho da curva média ocorreu na chamada **{_br_number(finish)}**, "
                   f"um horizonte **{_br_number(finish / short_end, 1)} vezes** maior que 200. "
                   "Esse horizonte indica a chamada em que apareceu o último ganho entre os episódios. "
                   "Cada execução encerra quando completa a descoberta ou atinge a cobertura máxima demonstrada.",
                   "", "O avaliador verifica as regiões de referência com um replay separado para determinar "
                   "se há alguma leitura elegível dentro de cada região. Como esta política não remede, "
                   "uma região sem leituras elegíveis nesse cenário não pode contar como descoberta. "
                   "Após o encerramento de um episódio, sua fração final permanece no cálculo da média. "
                   "Essa regra de parada usa a referência apenas na avaliação retrospectiva.", "",
                   "Para redesenhar a figura com os dados salvos, rode `python -m micnovelty coverage-cost "
                   "--report-only`. Para repetir o replay, rode `python -m micnovelty coverage-cost --workers 8` "
                   "no ambiente do benchmark."])
    if manifest["example"] is not None:
        row = manifest["example"]
        report.extend(["", f"Um caso que completou após 200 chamadas foi `{row['preset']}`, semente "
                       f"{row['seed']}. Essa execução encontrou as {row['regions']} regiões em "
                       f"{_br_number(row['calls_to_100'])} chamadas. A seleção usa a mediana inferior "
                       "dos episódios completos que exigiram mais de 200 chamadas."])
    (output / "results.md").write_text("\n".join(report) + "\n", encoding="utf-8")
