# MTSC 461 Introduction to Real Analysis: course materials

- `Lecture_Notes/` is the e-text, a Jupyter Book (MyST Markdown). Build it with `pip install -r Lecture_Notes/requirements.txt` and then `jupyter-book build Lecture_Notes/`. It is published to https://amokorie.github.io/real-analysis by `.github/workflows/deploy.yml`.
- Each chapter `Lecture_Notes/chNN/` holds `00-overview.md`, one `.md` per section, plus `code/`, `data/` (Excel datasets) and `figures/`.
- `Other_Datasets/` holds additional datasets and `datasets_list.md`.
- `_provenance/` holds the scripts and raw API responses used to build each dataset.
