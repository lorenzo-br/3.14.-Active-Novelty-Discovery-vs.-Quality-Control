"""Evidence figures and summary for the locked adaptive replay."""

from collections import defaultdict
from pathlib import Path

import numpy as np
from skimage.segmentation import find_boundaries

from .report import _plot_setup, _save, read_csv


LABELS = {
    "gp_qc": "GP + QC",
    "blocks": "Blocos fixos",
    "static": "SLICO fixo",
    "texture": "SLICO + textura",
    "probe": "Watershed com sondagem",
    "adaptive_locked": "Adaptativo selecionado",
}


def _curves(output, plt, manifest):
    groups = defaultdict(lambda: defaultdict(list))
    for row in read_csv(output / "calls.csv.gz"):
        if row["scenario"] == "mixed":
            groups[row["policy"]][row["preset"], row["seed"]].append(float(row["fraction_found"]))
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 4.1), layout="constrained")
    colors = ("#2968a1", "#a26b3c", "#6e7486", "#a664a2", "#c2922e", "#087954")
    for (arm, caption), color in zip(LABELS.items(), colors, strict=True):
        y = np.r_[0., 100 * np.mean(list(groups[arm].values()), axis=0)]
        ax.step(np.arange(len(y)), y, where="post", color=color, label=caption,
                lw=2.1 if arm in {"gp_qc", "adaptive_locked"} else 1.35)
    ax.set(title="Falhas mistas · orçamento igual", xlabel="Chamadas de espectroscopia",
           ylabel="Regiões de referência encontradas (%)")
    ax.legend(fontsize=7, frameon=False)
    comparisons = [row for row in read_csv(output / "paired_differences.csv")
                   if row["scenario"] == "mixed" and row["metric"] == "discovery_auc"
                   and row["method"] == "adaptive_locked" and row["baseline"] == "gp_qc"]
    for i, row in enumerate(comparisons):
        y = float(row["mean_delta"])
        if row["ci_low"]:
            bx.plot([float(row["ci_low"]), float(row["ci_high"])], [i, i],
                    c="#087954", lw=2, solid_capstyle="round")
        bx.plot(y, i, marker="o", c="#087954")
    bx.axvline(0, c="0.5", ls=":")
    bx.set_yticks(range(len(comparisons)), [r["preset"].replace("PTO_BEPS_", "") for r in comparisons])
    bx.set(title="Comparação pareada por preset", xlabel="Δ AUC · adaptativo − GP + QC")
    for a in (ax, bx):
        a.grid(axis="y", alpha=.23)
    fig.suptitle(f"Refinamento dos grupos · {manifest['budget']} chamadas por política", weight="bold")
    _save(fig, output, "adaptive_comparison")
    plt.close(fig)


def _partitions(output, plt, demo):
    scene, seed, before, after, trace = demo
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 4.2), layout="constrained")
    for ax, labels, title in zip(axes, (before, after), ("SLICO inicial", "Grupos após a aquisição"), strict=True):
        ax.imshow(scene.topography, cmap="gray")
        boundary = find_boundaries(labels, mode="inner")
        ax.imshow(np.ma.masked_where(~boundary, boundary), cmap="cool", vmin=0, vmax=1, alpha=.55)
        ax.set(title=title, xlabel="Coluna", ylabel="Linha")
    from matplotlib.colors import ListedColormap
    from matplotlib.patches import Patch

    new_edges = find_boundaries(after, mode="inner") & ~find_boundaries(before, mode="inner")
    axes[1].imshow(np.ma.masked_where(~new_edges, new_edges), cmap=ListedColormap(["#43f1e3"]), alpha=.9)
    checked = [row for row in trace if row["partition_changed"]]
    updates = axes[1].scatter([row["col"] for row in checked], [row["row"] for row in checked], facecolors="none",
                             edgecolors="#ffde5a", lw=.9, s=30, label="Chamada que alterou os grupos")
    axes[1].legend(handles=[Patch(color="#43f1e3", label="Novas bordas"), updates], fontsize=7, loc="lower right")
    fig.suptitle(f"{scene.name} · semente {seed} · {len(checked)} atualizações", weight="bold")
    _save(fig, output, "adaptive_partitions")
    plt.close(fig)


def make_adaptive_report(output, manifest, summary, demo):
    output = Path(output)
    plt = _plot_setup()
    _curves(output, plt, manifest)
    if demo is not None:
        _partitions(output, plt, demo)
    mixed = {row["policy"]: row for row in summary if row["scenario"] == "mixed"}
    static, gain, baseline = (mixed[arm] for arm in ("static", "adaptive_locked", "gp_qc"))
    better = (gain["discovery_auc"] > max(static["discovery_auc"], baseline["discovery_auc"])
              and gain["accepted_artifacts"] <= baseline["accepted_artifacts"])
    lines = [
        "# Refinamento espectral de superpixels", "",
        f"Perfil {manifest['profile']}. {manifest['development_episodes']} episódios de desenvolvimento e "
        f"{manifest['test_episodes']} episódios de teste, com {manifest['budget']} chamadas por episódio.", "",
        "O algoritmo inicia na topografia e usa somente curvas solicitadas e aprovadas pelo QC. "
        "As máscaras usadas pelo avaliador ficam fora da aquisição. O protocolo registra a escolha antes "
        "do teste externo ao ajuste. As sementes de teste são novas, e as três imagens já haviam sido estudadas.", "",
        "| Preset no teste | Variante escolhida no desenvolvimento | Passou pelos critérios de desenvolvimento |",
        "|---|---|---|",
    ]
    for name, choice in manifest["selection"].items():
        label = manifest["arms"][choice["chosen"]]["label"]
        lines.append(f"| {name} | {label} | {'Sim' if choice['eligible'] else 'Não, variante exploratória'} |")
    lines.extend(["", "## Cenário misto · teste com configuração congelada", "",
                  "| Política | AUC | Regiões ao final | Artefatos aceitos | Sondagens | Atualizações |",
                  "|---|---:|---:|---:|---:|---:|"])
    for arm, row in mixed.items():
        lines.append(f"| {LABELS[arm]} | {row['discovery_auc']:.3f} | {row['fraction_discovered']:.1%} | "
                     f"{row['accepted_artifacts']:.2f} | {row['boundary_probes']:.2f} | {row['partition_changes']:.2f} |")
    lines.extend(["", "## Decisão", "",
                  ("A variante escolhida superou as duas referências em AUC média no cenário misto, "
                   "sem aumentar artefatos aceitos. As diferenças por preset e cenário continuam relevantes."
                   if better else "A variante escolhida não superou ao mesmo tempo GP + QC e SLICO fixo em AUC "
                   "média sob o limite de artefatos do GP. O GP + QC permanece o padrão."),
                  "", "Atualizações de SLICO e divisões por watershed são operações diferentes. O CSV de "
                  "chamadas registra os eventos e distingue sondagem, falha de qualidade e confirmação. "
                  "A análise mede descoberta de referências de replay e ainda requer validação em espécimes novos."])
    (output / "results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
