# Version-by-version commit guide

The marking scheme says a repository with one final upload, or results with no logs, will be questioned.
So commit **one version per working session, after you have actually run that step**. `release.sh` stages
only the files of one version and commits with the real current time (do not fake or backdate commits;
the instructor can see them, and it defeats the point).

First time:
```bash
cd yolov9-ad-reproduction
git remote add origin https://github.com/<your-user>/<your-repo>.git   # after creating an empty repo on GitHub
```

| Version | When to commit (after doing...) | Command |
|---|---|---|
| v0.1 | Repo created, `00_setup_env.sh` run, you have edited the annotation notes in your own words | `bash release.sh v0.1 && git push -u origin main --tags` |
| v0.2 | COCO val2017 and weights downloaded (`01`, `02`) | `bash release.sh v0.2 && git push origin main --tags` |
| v0.3 | `03_eval_pretrained.sh` finished for at least one model; logs and `results/metrics/*.json` exist | `bash release.sh v0.3 && git push origin main --tags` |
| v0.4 | `compare_with_paper.py` run; you wrote why any gap exists | `bash release.sh v0.4 && git push origin main --tags` |
| v0.5 | KITTI converted and fine-tuning run finished (or at least a first complete run) | `bash release.sh v0.5 && git push origin main --tags` |
| v0.6 | Curves plotted, `docs/REPORT_TEMPLATE.md` filled in | `bash release.sh v0.6 && git push origin main --tags` |
| v0.7 | (optional) PGI vs GELAN ablation finished | `bash release.sh v0.7 && git push origin main --tags` |

Tips
* Between versions you can make small extra commits yourself (`git add -A; git commit -m "fix batch size"`), which looks more natural than only tagged releases.
* If a run fails, commit the failing log too and write a line on what you changed. Honest logs earn marks.
* Colab sessions end: save `logs/` and `results/` to Drive or push before the session closes.
* If `release.sh` says "nothing staged", that step has not produced files yet.
