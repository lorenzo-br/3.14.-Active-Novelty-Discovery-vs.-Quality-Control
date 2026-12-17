# Submission files

| Item | Content |
| --- | --- |
| Video | _Link to be added after recording_ |
| [Project summary](EmergeCheck_Project_Summary.pdf) · [Editable version](EmergeCheck_Project_Summary.docx) | Two pages on the method, simulator results, and limits |
| [Executed notebook](../novelty_vs_quality_control.ipynb) | Replays the selected policy and checks its decisions against the archived benchmark |
| [Presentation script](pitch/README.md) | Narration and slide figures for the video |

The repository's `submission/` directory also contains `microscopy_314_submission.zip` (the main reproducible package) and `microscopy_314_public_validation.zip` (the optional transfer check as a separate download). The main package includes the archived results for the notebooks, full acquisition logs for the core simulator benchmarks and the PZT transfer, and the tables and figures for the additional studies. To regenerate the ZIPs from the checkout, run `python -m scripts.package_submission`.

The official form requests one submission per team per challenge, a short video, a one- or two-page summary, and a public link to the final code with a README. [Official submission page](https://kaliningroup.github.io/mic_hackathon_3/submissions/)

## Earlier automated presentation

The scripts below rebuild an earlier two-page PDF and a synthetic-voice video from the archived results. The submitted summary is the EmergeCheck document above, and the submitted video is recorded from the presentation script. With the project environment active, run the following from the project root to rebuild the earlier PDF and transcript in a separate directory.

```text
python -m scripts.build_submission --results results/full-revision --output results/reproduced/presentation
```

On Windows, `powershell -File scripts/build_video.ps1` rebuilds the video, captions, and presentation files under `submission/`. Run it in an extracted copy to keep the published presentation intact. It uses `ffmpeg` and `ffprobe` on PATH and the installed Microsoft Zira Desktop voice. In the full checkout, `python -m scripts.build_rehearsal` rebuilds the rehearsal figures and kit under `submission/pitch/`.
