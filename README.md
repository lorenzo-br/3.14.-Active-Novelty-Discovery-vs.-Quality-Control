# Active Novelty Discovery vs. Quality Control

Microscopy Hackathon 3 · Challenge 3.14

An active microscopy agent uses separate scores for measurement quality and unusual hysteresis opening. The selected policy uses a Gaussian process with a Matérn 5/2 kernel to choose the next point. It rejects likely artifacts, leaves inconclusive readings out of the model, and flags high-quality readings with rare responses as candidates for physical follow-up. The submitted policy moves on after each measurement. The study also tests whether selective repeats are worth their cost. [Main notebook](novelty_vs_quality_control.ipynb) · [Implementation](micnovelty/agent.py)

## Simulator result

The benchmark uses three recorded PbTiO₃ maps, 2,700 paired episodes and a budget of 200 spectroscopy calls per episode. Models are fit on two maps and evaluated on the third in each fold. Under mixed injected faults, the selected policy reduced accepted artifacts from **17.10 to 0.73 per episode**. The fraction of reference regions discovered fell from **41.2% to 39.3%**, and discovery AUC fell from **0.274 to 0.246**. The maps had informed earlier development. Reference regions are candidate signal patterns, and their physical origin would require independent measurements. [Benchmark report](results/full-revision/results.md) · [Policy selection](results/full-revision/selection.json)

[Two-page summary](submission/research_summary.pdf) · [Video (1 min 58 s)](submission/presentation.mp4) · [Submission files](submission/README.md)

## Reproduce

Run from the repository root or the extracted main ZIP. Use Python 3.12 and the pinned environment. With Conda, create it with `conda create -n mexpsimu python=3.12 pip` and activate it with `conda activate mexpsimu`. A standard Python virtual environment also works. On Windows, place it in a short path outside a deeply nested checkout so JupyterLab's files fit within the system path limit.

```text
python -m pip install -r requirements-lock.txt
python -m pip check
python -m ipykernel install --sys-prefix --name mexpsimu --display-name "Python (mexpsimu)"
python -m unittest discover -s tests -v
python -m micnovelty benchmark --profile quick --revision --output results/reproduced/quick-revision
python -m notebook novelty_vs_quality_control.ipynb
```

In Jupyter, select **Python (mexpsimu)**. The main notebook makes 200 calls on each of the three PTO maps with a fixed seed and checks the positions and decisions against the archived log. The simulator recordings come with `mexpsimu` and are available as soon as the environment is installed.

To regenerate the full simulator evaluation in a separate directory, run `python -m micnovelty benchmark --profile full --revision --workers 4 --output results/reproduced/full-revision`. Adjust `--workers` to your machine. [Additional experiments and reproduction commands](docs/experiments.md)

## Repository map

| Path | What to find |
| --- | --- |
| [challenge/](challenge/README.md) | Original challenge brief and organizer's quickstart |
| [data/](data/README.md) | Data provenance, preset names, checksums, and access instructions |
| [micnovelty/](micnovelty/) · [tests/](tests/) | Proposal implementation, replay benchmarks, and automated tests |
| [results/](results/) | Archived manifests, per-call logs, per-episode tables, and reports |
| [submission/](submission/README.md) | Video, technical summary, and reproducible packages |

The optional **external PZT transfer check** uses one independent public field with models calibrated on PTO. It has its own notebook and download instructions. [External validation](docs/external-validation.md)
