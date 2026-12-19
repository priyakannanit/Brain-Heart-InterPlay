# Brain–Heart Interplay 

A modular, offline Python project that displays reference values transcribed from the research paper and generates tables, charts, reports, and clearly labelled illustrative diagnostic figures.

> **Scientific integrity notice:** This project does not load `DREAMER.mat`, train a CNN, perform inference, or evaluate a dataset. The reported accuracy and VAD values are paper-reference values. The confusion matrices and ROC curves are synthetic visualization examples only; they are not reconstructed paper results or model predictions.

## Features

- Separate EEG-only, ECG-only, and EEG+ECG fusion accuracy table.
- Valence, Arousal, Dominance metric table.
- Master CSV table and browser-viewable HTML dashboard.
- Separate SVG charts for accuracy, VAD metrics, and signal-window reference values.
- Illustrative confusion-matrix layouts and ROC curve examples, prominently marked synthetic.
- Text reports documenting the data source and limitations.
- No external Python dependencies; uses the Python standard library only.

## Project structure

```text
Brain_Heart_Interplay_Paper_Reference/
├── main.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── paper_reference_values.py
├── src/
│   ├── console.py
│   ├── table_builder.py
│   ├── svg_charts.py
│   ├── demo_diagnostics.py
│   ├── report_builder.py
│   └── pipeline.py
└── outputs/
    ├── tables/
    ├── graphs/
    ├── confusion_matrices/
    ├── roc_curves/
    └── reports/
```

## Requirements

- Windows 10/11, Linux, or macOS
- Python 3.9+
- No `DREAMER.mat` file required
- No pip dependencies required

SVG charts can be opened in any modern browser and inserted into reports or presentations. CSV files open in Excel.

## Run on Windows

Open CMD in this folder:

```bat
python --version
python -m venv venv
venv\Scripts\activate
python main.py
```

No `pip install` step is necessary. `requirements.txt` is intentionally empty apart from its explanatory comment. This also avoids the Matplotlib wheel/compiler issue encountered in some 32-bit Python environments.

## Run in Google Colab

Upload/extract the project folder, then:

```python
%cd /content/Brain_Heart_Interplay_Paper_Reference
!python main.py
```

## Outputs

- `outputs/tables/01_model_accuracy.csv`
- `outputs/tables/02_vad_metrics.csv`
- `outputs/tables/03_window_accuracy.csv`
- `outputs/tables/04_master_results.csv`
- `outputs/tables/results_dashboard.html`
- `outputs/graphs/*.svg`
- `outputs/confusion_matrices/*_illustrative.svg`
- `outputs/roc_curves/*_illustrative_roc.svg`
- `outputs/reports/run_summary.txt`
- `outputs/reports/methodology_and_limitations.txt`

## Reference values currently encoded

- EEG-only CNN accuracy: 82.21%
- ECG-only CNN accuracy: 85.62%
- Combined EEG + ECG CNN accuracy: 95.00%
- Average VAD metrics: accuracy 94.8%, precision 94.2%, recall 94.6%, specificity 95.1%, F1-score 94.4%, AUC 96.0%.

The per-dimension VAD values and signal-window values are stored in `data/paper_reference_values.py`. Verify all entries against the final paper before academic use; values previously supplied in the earlier demo may need source-table confirmation.

## GitHub upload

```bash
git init
git add .
git commit -m "Add Project "
git branch -M main
git remote add origin https://github.com/USERNAME/REPOSITORY.git
git push -u origin main
```

Replace `USERNAME/REPOSITORY` with your GitHub repository details.

## License

Add the license required by your institution or project owner before public distribution.
"# Brain-Heart-InterPlay" 
