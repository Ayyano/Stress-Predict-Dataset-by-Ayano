<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark) and (max-width: 640px)" srcset="docs/assets/branding/hero-mobile-dark.svg?v=astonishing3">
  <source media="(prefers-color-scheme: light) and (max-width: 640px)" srcset="docs/assets/branding/hero-mobile-light.svg?v=astonishing3">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/branding/hero-dark.svg?v=astonishing3">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/branding/hero-light.svg?v=astonishing3">
  <img alt="Stress-Predict Dataset by Ayano — synthetic educational dataset, not clinical data" src="docs/assets/branding/hero-light.svg?v=astonishing3" width="100%">
</picture>

# Stress-Predict Dataset by Ayano

**A 600-participant synthetic wearable dataset, a research notebook, and a local-first assessment app — built to learn, not to diagnose.**

[![Synthetic Data](https://img.shields.io/badge/Data-Synthetic%20only-A78BFA?style=for-the-badge)](#dataset)
[![Educational](https://img.shields.io/badge/Purpose-Educational%20%2F%20prototyping-2DD4BF?style=for-the-badge)](#what-this-is--and-is-not)
[![Python Jupyter](https://img.shields.io/badge/Python-Jupyter%20notebook-60A5FA?style=for-the-badge&logo=python&logoColor=white)](#quick-start)
[![FastAPI](https://img.shields.io/badge/App-FastAPI%20local--first-2DD4BF?style=for-the-badge&logo=fastapi&logoColor=white)](#desktop-app-api)
[![Electron optional](https://img.shields.io/badge/Electron-optional%20shell-60A5FA?style=for-the-badge&logo=electron&logoColor=white)](#running-the-neuropulse-desktop-app)
[![License not specified](https://img.shields.io/badge/License-Not%20specified-lightgrey?style=for-the-badge)](#license)

[Overview](#overview) · [Dataset](#dataset) · [Architecture](#architecture) · [Quick start](#quick-start) · [API](#desktop-app-api) · [Showcase](#interactive-showcase) · [Security & privacy](#security-and-privacy) · [FAQ](#faq)

</div>

> [!WARNING]
> **Research and privacy notice:** The supplied datasets are **synthetic** and intended for education, prototyping, and pipeline testing. This is **not** the real Stress-Predict dataset, model output and generated reports are **not medical diagnoses** or clinically validated advice, and nothing here is a medical device. The desktop app can store manually entered assessment data locally; do not enter real patient information unless you have an appropriate, secured environment and authorization.

<img alt="Animated ECG divider" src="docs/assets/decorations/divider.svg?v=astonishing3" width="100%">

## Overview

This repository contains a Jupyter-based machine-learning workflow for exploring stress prediction from **synthetic** wearable-style and questionnaire data. It also includes two synthetic dataset artifacts and a separately packaged local desktop assessment application, NeuroPulse AI.

The research workflow in [`finally.ipynb`](finally.ipynb) loads or creates a 600-row synthetic dataset, engineers baseline-relative heart-rate and respiration features, compares classifiers, and produces evaluation visualizations and PDF reports. The companion [`synthetic_stress_predict_600_participants.csv`](synthetic_stress_predict_600_participants.csv) contains 17 columns and balanced binary labels.

[`NeuroPulse_AI_Pathology_Pro_v9.zip`](NeuroPulse_AI_Pathology_Pro_v9.zip) contains a separate local-first assessment application. After extraction, it combines a FastAPI/Python inference and reporting backend with a static HTML/CSS/JavaScript interface, SQLite storage, and an optional Electron desktop shell.

The notebook, datasets, and desktop app are **distinct deliverables**. The app's source tree is stored inside the ZIP; it is not installed as a root-level web service, and the app does not import the notebook as a Python module.


<img alt="At a glance: synthetic cohort to wearable signals to baseline deltas to model comparison to labelled reports" src="docs/assets/diagrams/at-a-glance.svg?v=astonishing3" width="100%">

## What this is — and is not

| ✅ This repository is | 🚫 This repository is not |
| --- | --- |
| A synthetic, class-balanced dataset (600 rows, 17 columns) for learning and pipeline testing | The real [Stress-Predict-Dataset](https://github.com/italha-d/Stress-Predict-Dataset) — only the raw-file *layout* was modeled on it; every value here is synthetic |
| A research notebook: baseline-relative HR/RR features, classifier comparison, plots, PDF reports | A clinically validated model — metrics describe this generated sample and pipeline only |
| A local-first desktop assessment app (FastAPI + static frontend + SQLite, optional Electron) | A medical device, diagnosis tool, or hardened multi-user service |
| A safe sandbox for prototyping wearable-ML workflows end to end | A substitute for representative, consented, clinically governed data |

## Deliverables at a glance

<img alt="Three deliverables: synthetic dataset table, research notebook cells, NeuroPulse app window with demo gauge" src="docs/assets/diagrams/deliverables.svg?v=astonishing3" width="100%">

| Deliverable | File | What it does |
| --- | --- | --- |
| 📓 Research notebook | [`finally.ipynb`](finally.ipynb) | Loads/generates the synthetic dataset, engineers baseline-relative HR/RR features, compares classifiers with stratified splits/CV, plots, ReportLab PDFs, Dash dashboard cell, optional Ollama |
| 🧪 Processed dataset | [`synthetic_stress_predict_600_participants.csv`](synthetic_stress_predict_600_participants.csv) | 600 synthetic rows × 17 columns, balanced 300/300 labels, six 100-row cohorts |
| ⌚ Raw-style archive | [`synthetic_stress_predict_raw_data_S001_S600.zip`](synthetic_stress_predict_raw_data_S001_S600.zip) | Per-participant Empatica E4-style folders (`ACC`, `BVP`, `EDA`, `HR`, `IBI`, `TEMP`, tags, participant info) for `S001`–`S600`; layout modeled on the open Stress-Predict-Dataset, values synthetic |
| 🖥️ Desktop app | [`NeuroPulse_AI_Pathology_Pro_v9.zip`](NeuroPulse_AI_Pathology_Pro_v9.zip) | Local-first assessment app: FastAPI backend, static HTML/CSS/JS frontend, SQLite, optional Electron, 14-step assessment, PDF reports |
| 🎨 Original banner | [`assets/stress-project-banner.svg`](assets/stress-project-banner.svg) | The project's earlier banner artwork, kept for reference |
| 🌐 3D showcase | [`docs/showcase/index.html`](docs/showcase/index.html) | Standalone Three.js particle ECG + orbiting signal nodes (documentation only, separate from production) |

<details>
<summary><strong>Notebook and app feature details</strong></summary>

### Research notebook

- Finds a suitable CSV or generates the deterministic 600-participant dataset.
- Resolves dataset columns, handles missing values, audits outliers, and engineers changes relative to resting heart rate and respiration.
- Compares multiple scikit-learn models and optional XGBoost/LightGBM models using stratified splits and cross-validation.
- Generates model comparison tables, cohort analysis, plots, and PDF reports.
- Includes notebook cells for a Dash-based interactive dashboard and an optional local Ollama integration.

### NeuroPulse app (source inside the ZIP)

- A guided 14-step assessment, review screen, results dashboard, live report, and saved-records view.
- Full multimodal and wearable-only model predictions, reference comparisons, and participant-specific prior-visit summaries.
- Local SQLite persistence and downloadable PDF reports.
- A paced-breathing guide, three visual themes (Sage, Mist, Evening), and optional synthesized ambient audio (rain, ocean, felt piano, singing bowl; starts muted).
- Browser-based operation or an Electron window on macOS, Linux, and Windows.

</details>

## Dataset


<img alt="Signals anatomy: synthetic participant with wearable watch, HR RR EDA TEMP cards with sparklines, PSS and STAI questionnaire scores" src="docs/assets/diagrams/signals-anatomy.svg?v=astonishing3" width="100%">

<img alt="Dataset composition: 600 synthetic rows, 300 per label, 6 cohorts of 100, 17 columns, 0 real people" src="docs/assets/charts/dataset-composition.svg?v=astonishing3" width="100%">

The processed CSV has **600 synthetic records, 17 columns, and 300 rows per label**. The generator creates six 100-row demographic cohorts. Class balance is by construction — it says nothing about real-world stress prevalence.

<img alt="Dataset schema: the 17 columns grouped into identity, questionnaires, cardiac, respiration, EDA and thermal, label and time" src="docs/assets/diagrams/dataset-schema.svg?v=astonishing3" width="100%">

| Group | Columns | Notes |
| --- | --- | --- |
| Identity | `Participant_ID`, `Assigned Name` | Synthetic identifiers, not real people |
| Demographics + questionnaires | `Age`, `Gender`, `PSS`, `STAI-State`, `STAI-Trait` | Perceived-stress and anxiety-inventory style scores |
| Cardiac (HR) | `HR`, `Stroop HR`, `Interview HR`, `Hyperventilation HR` | Resting heart rate plus three task heart rates |
| Respiration (RR) | `RR`, `Stress Resp Rate` | Resting and stress respiration rates |
| Electrodermal + thermal | `Mean EDA`, `Skin Temp` | Wearable-style summary signals |
| Label + time | `Label`, `Time` | Balanced binary label (300 × `0`, 300 × `1`) and timestamp |

The separate raw-data ZIP contains `Raw_data/S001` through `Raw_data/S600`, with synthetic wearable-style signal files. Its README states that the file layout is modeled after the open [Stress-Predict-Dataset](https://github.com/italha-d/Stress-Predict-Dataset) — that is layout inspiration only; the values in this repository remain synthetic. The NeuroPulse app creates its own dataset in `local_data/dataset` by default; it does not automatically ingest the root archive.

> [!IMPORTANT]
> Notebook and app metrics are computed on synthetic data. They describe this generated sample and experimental pipeline only — do not interpret them as evidence of real-world or clinical predictive performance.

## Architecture

<img alt="System architecture: notebook pipeline from synthetic CSV through feature engineering to model comparison, plots, PDFs and Dash; packaged app from static frontend through FastAPI to SQLite and optional Electron" src="docs/assets/diagrams/architecture.svg?v=astonishing3" width="100%">

<img alt="Data flow: signals and questionnaires become baseline deltas, classifiers and reports in the notebook; the app flows from 14-step assessment through FastAPI and the model engine to SQLite and PDF" src="docs/assets/diagrams/data-flow.svg?v=astonishing3" width="100%">

```mermaid
flowchart LR
    CSV["Synthetic CSV<br/>600 rows · 17 cols"] --> FE["Baseline-relative<br/>HR / RR features"]
    FE --> MODELS["scikit-learn + optional<br/>XGBoost / LightGBM"]
    MODELS --> OUT["Plots · tables<br/>ReportLab PDFs"]
    MODELS --> DASH["Dash dashboard cell<br/>optional Ollama"]
    UI["Static frontend<br/>14-step assessment"] --> API["FastAPI backend<br/>127.0.0.1:8765"]
    API --> ENGINE["Model engine<br/>full + wearable-only"]
    ENGINE --> DB[("SQLite records<br/>local, unencrypted")]
    ENGINE --> PDF["PDF report"]
    ELECTRON["Electron shell<br/>(optional)"] -.-> UI
```

The desktop app initializes its own model engine at backend startup using a CSV in its configured data directory, if available, or otherwise generates its built-in synthetic dataset.

<details>
<summary><strong>Technology stack</strong></summary>

| Area | Technologies found in the repository |
| --- | --- |
| Research | Python 3 / Jupyter, NumPy, pandas, SciPy, scikit-learn, XGBoost, LightGBM |
| Notebook charts and reports | Matplotlib, Seaborn, Plotly, ReportLab, Dash |
| Desktop app backend | Python, FastAPI, Uvicorn, Pydantic, SQLite, NumPy, pandas, SciPy |
| Desktop app models | scikit-learn, with optional XGBoost and LightGBM; a NumPy/SciPy fallback is implemented |
| Desktop app frontend | HTML, CSS, vanilla JavaScript, Canvas charts, Web Audio API |
| Desktop shell | Electron and electron-builder |

There is no root-level `package.json` or Python dependency manifest. The desktop app has its own files inside the ZIP at `neuropulse-ai/backend/requirements.txt` and `neuropulse-ai/electron/package.json`.

</details>

## Quick start

**Prerequisites**

- Python 3.10 or later is recommended for the notebook. Its recorded kernel is Python 3.10; the notebook's first cell installs some, but not all, of its imports.
- Python 3.9 or later for the NeuroPulse app, as stated by its included setup instructions and launch scripts.
- Node.js 18 or later only if using the Electron shell or building its installers.
- A modern browser for the web interface. Internet access is needed for the initial Python/npm package installs; the desktop app itself defaults to a loopback address.

```bash
git clone https://github.com/Ayyano/Stress-Predict-Dataset-by-Ayano.git
cd Stress-Predict-Dataset-by-Ayano
```

### Running the research notebook

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install jupyterlab numpy pandas scipy scikit-learn matplotlib seaborn reportlab xgboost lightgbm dash plotly openpyxl
jupyter lab finally.ipynb
```

On Windows PowerShell, create and activate the environment with `py -3 -m venv .venv` and `.\.venv\Scripts\Activate.ps1`, then run the same `pip install` line. The notebook's first setup cell also runs `pip install -q reportlab xgboost lightgbm`. Run notebook cells from top to bottom in the environment where the dependencies are installed.

The notebook searches common runtime locations for a CSV and falls back to generating its synthetic dataset when one is not found. On a local checkout, confirm the selected CSV in the notebook output if you have additional CSV files in the working tree. Notebook-generated tables, figures, and reports are written under `results/` (or `/content/results` in a Colab-style environment). The later interactive dashboard cell writes report artifacts under `clinical_reports/`.

> [!CAUTION]
> The notebook includes a cell that starts a Dash server and attempts to create a public Cloudflare quick tunnel. Read [Security and privacy](#security-and-privacy) before executing that cell.

### Running the NeuroPulse desktop app

Extract the bundled source:

```bash
unzip -q NeuroPulse_AI_Pathology_Pro_v9.zip -d neuropulse-app
cd neuropulse-app/neuropulse-ai
```

On macOS/Linux, run the launcher:

```bash
./start_mac_linux.sh
```

On Windows, run `start_windows.bat` from the extracted `neuropulse-ai` directory. The launchers create a local `.venv` and install `backend/requirements.txt` on first launch, then start the backend at `http://127.0.0.1:8765`. If Electron's dependencies are installed, the launcher opens the desktop window instead of the browser.

For browser mode without a launcher, install the backend dependencies and start the server:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r backend/requirements.txt
python -m backend.server
```

Then open `http://127.0.0.1:8765`. On Windows, use the equivalent `.venv\Scripts\activate` command.

To run the Electron shell directly, first set up the Python environment above, then:

```bash
cd electron
npm install
npm start
```

## Notebook workflow and outputs

<img alt="Notebook journey: load or generate, clean and audit, delta features, compare models, charts and PDF" src="docs/assets/diagrams/notebook-journey.svg?v=astonishing3" width="100%">

The notebook is organized into data handling and preprocessing, split/cross-validation and ablation, model fitting/tuning and ensembles, visual evaluation, and PDF reporting. It includes a further multi-agent-style orchestration example and Dash dashboard code. The optional local Ollama calls target the configured Ollama endpoint; they are not required for the packaged app's FastAPI inference.

The notebook evaluates synthetic data, so its metrics describe this generated sample and experimental pipeline only.

<details>
<summary><strong>Desktop app internals: frontend, backend, database, reports</strong></summary>


<img alt="App journey: welcome, 14-step assessment, FastAPI brain, results dashboard, saved records and PDF" src="docs/assets/diagrams/app-journey.svg?v=astonishing3" width="100%">

### Frontend

`frontend/index.html` defines the UI views: welcome, 14-step assessment questionnaire, review, results, live report, and saved reports. `frontend/app.js` handles navigation, draft autosave, input validation, API calls, and view rendering. `frontend/charts.js` draws the dashboard charts; `frontend/styles.css` provides responsive styling, theme variants, animations, and reduced-motion handling; `frontend/audio.js` synthesizes optional sound locally in the browser.

### Backend and model

`backend/server.py` serves the static frontend and FastAPI routes. At startup, `backend/ml_engine.py` loads a compatible CSV from the data directory or generates the deterministic 600-row dataset, prepares features, and trains models. The full feature set contains 23 features (19 wearable-derived and 4 questionnaire features); a separate wearable-only model is also used. The preferred scikit-learn path includes a soft-voting ensemble and model comparisons; XGBoost and LightGBM are optional. If scikit-learn is unavailable, the module includes a NumPy/SciPy model fallback.

`backend/dataset.py` implements the generated dataset and column matching. `backend/storage.py` persists assessments in SQLite. `backend/pdf_report.py` builds the downloadable report using ReportLab and Matplotlib.

The Electron shell in `electron/main.js` starts the local Python backend and loads it in a BrowserWindow. `electron/preload.js` exposes the PDF-save bridge with context isolation enabled and Node integration disabled.

### Database

The app creates a local SQLite database named `neuropulse_records.sqlite3` with an `assessments` table. Its columns are `id`, `created_at`, `participant_name`, `anon_id`, `age`, `gender`, `verdict`, `stress_probability`, `triage_severity`, `payload_json`, and `result_json`. Browser use stores this by default under `neuropulse-ai/local_data/`; Electron sets the data directory under the app's OS-specific user-data path. Values are stored as ordinary local SQLite data, not encrypted by the app.

### Reports and PDF generation

The notebook creates evaluation figures and research/viva PDFs in its output directories. The desktop app's `POST /api/report/pdf` endpoint turns an analysis result into a downloadable PDF with assessment values, model interpretation, charts, reference comparisons, and a non-diagnostic disclaimer. `frontend/app.js` calls this endpoint; the Electron bridge can present a native save dialog for the returned PDF bytes.

</details>

## Desktop app API

The backend exposes interactive OpenAPI documentation at `http://127.0.0.1:8765/api/docs`.

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/health` | Backend status, model mode, loaded-model count, and dataset source. |
| `POST` | `/api/analyze` | Validate input, run inference, attach prior visits matching the participant name, and optionally save the assessment. |
| `POST` | `/api/report/pdf` | Generate a PDF from a result object. |
| `GET` | `/api/records` | List up to 100 saved assessment summaries. |
| `GET` | `/api/records/{record_id}` | Retrieve a saved assessment and its matching prior-visit summary. |
| `DELETE` | `/api/records/{record_id}` | Delete one saved assessment. |

There is no login, API token, or authorization layer in the current backend. `/api/analyze` accepts JSON fields `participant_name`, `age`, `gender`, `pss_score`, `stai_state`, `stai_trait`, `hr`, `stroop_hr`, `interview_hr`, `hypervent_hr`, `rr`, `stress_rr`, `mean_eda`, `skin_temp`, and optional boolean `save_record` (defaults to `true`). Values are range-checked by the Pydantic request model; invalid input returns HTTP 422. A missing record returns HTTP 404. PDF-generation failures are returned as HTTP 500.

Example health check:

```bash
curl http://127.0.0.1:8765/api/health
```

Example assessment using fictional values (nothing is saved):

```bash
curl -X POST http://127.0.0.1:8765/api/analyze \
  -H 'Content-Type: application/json' \
  -d '{
    "participant_name": "Example_Research_001",
    "age": 29,
    "gender": "Female",
    "pss_score": 18,
    "stai_state": 42,
    "stai_trait": 40,
    "hr": 72,
    "stroop_hr": 81,
    "interview_hr": 87,
    "hypervent_hr": 84,
    "rr": 14,
    "stress_rr": 19,
    "mean_eda": 2.1,
    "skin_temp": 33.1,
    "save_record": false
  }'
```

The analysis response separates measured values, derived features, backend predictions, and interpretive observations.

### Environment variables

The app backend reads these variables; all are optional:

| Variable | Default | Purpose |
| --- | --- | --- |
| `NEUROPULSE_HOST` | `127.0.0.1` | Backend bind address. |
| `NEUROPULSE_PORT` | `8765` | Backend port. |
| `NEUROPULSE_DATA_DIR` | `neuropulse-ai/local_data` | Directory for the generated/loaded dataset and SQLite records. The Electron shell sets this to its application user-data directory. |

The notebook's interactive dashboard cell separately reads `OLLAMA_URL` (default `http://localhost:11434/api/generate`) and `OLLAMA_MODEL` (default `mistral`) for its optional local Ollama integration. These are not backend app settings. No API keys or credentials are required by the checked-in project.

```bash
NEUROPULSE_PORT=8766 python -m backend.server
```

## Repository structure

```text
.
├── assets/
│   └── stress-project-banner.svg
├── docs/
│   ├── README-MAINTENANCE.md
│   ├── assets/                  # generated README visuals (see tools/)
│   └── showcase/                # standalone Three.js documentation demo
├── tools/
│   └── generate_readme_assets.py
├── finally.ipynb
├── live preview and download clinical pdfs reports
├── NeuroPulse_AI_Pathology_Pro_v9.zip
├── synthetic_stress_predict_600_participants.csv
├── synthetic_stress_predict_raw_data_S001_S600.zip
└── readme.md
```

The extensionless `live preview and download clinical pdfs reports` file is a notebook-style code export (it begins with an IPython `!pip` command), not a standard standalone Python module.

<details>
<summary><strong>App source layout after extracting the ZIP</strong></summary>

```text
neuropulse-ai/
├── backend/
│   ├── dataset.py
│   ├── ml_engine.py
│   ├── pdf_report.py
│   ├── requirements.txt
│   ├── server.py
│   └── storage.py
├── electron/
│   ├── main.js
│   ├── package.json
│   └── preload.js
├── frontend/
│   ├── app.js
│   ├── audio.js
│   ├── charts.js
│   ├── index.html
│   └── styles.css
├── tests/
│   └── test_e2e.py
├── start_mac_linux.sh
└── start_windows.bat
```

The package also includes platform launcher scripts and app icons.

</details>

## Interactive showcase

[`docs/showcase/`](docs/showcase/index.html) is a standalone documentation demo — a Three.js particle ECG waveform with orbiting signal nodes (HR, RR, EDA, TEMP, PSS, STAI) in the same navy/teal/blue/violet identity as this README. It is separate from the production app, reads no data, and carries the same synthetic-data disclaimer on the page. Open `docs/showcase/index.html` in a browser (internet needed for the Three.js CDN module; a graceful fallback message appears if it cannot load). Drag to orbit, scroll to zoom.

## Security and privacy

- The desktop backend defaults to `127.0.0.1` and the app code does not require cloud inference. This is a local-use design, not a security boundary.
- The backend has no authentication or authorization, enables permissive CORS, and stores participant names, measurements, and report data in a local SQLite database without application-level encryption. Do not bind it to a public or untrusted network; changing `NEUROPULSE_HOST` away from loopback can expose the unauthenticated API.
- The browser frontend autosaves an in-progress assessment draft in `localStorage`; clear the browser's site data when using a shared device.
- The notebook's final interactive dashboard cell starts a server bound to `0.0.0.0` and attempts to download/run `cloudflared` to create a public quick tunnel. Anyone with the resulting URL may be able to access the dashboard for the duration of the tunnel. Avoid that cell with private data, and inspect its behavior before running it in any environment.
- The repository's supplied records are synthetic. Use only data you are authorized to process, and secure the host filesystem and any exported reports.

## Validation, testing, and build

The desktop API validates assessment values and required fields with Pydantic. Invalid requests return HTTP 422; missing record IDs return HTTP 404. The frontend displays validation and request status in the UI, and the backend logs errors such as PDF-generation failures. The research notebook is an interactive workflow rather than a separately packaged service, so cell errors appear in notebook output.

The app bundle includes an end-to-end test script. From the extracted `neuropulse-ai` directory, install backend requirements and run:

```bash
python3 -m pip install -r backend/requirements.txt
python3 -m pip install httpx
python3 tests/test_e2e.py
```

The test uses FastAPI's `TestClient` (which requires `httpx`); `httpx` is not listed in the app's runtime requirements. The script exercises health and analysis endpoints, input validation, PDF responses, local record operations, and frontend asset serving. It writes verification PDF files under `tests/`. There is no root-level automated test configuration.

<details>
<summary><strong>Electron build commands</strong></summary>

The Electron project defines these npm scripts in `electron/package.json`:

| Command (from `neuropulse-ai/electron/`) | Result |
| --- | --- |
| `npm start` | Run the Electron app. |
| `npm run build:win` | Build Windows NSIS and MSI targets. |
| `npm run build:mac` | Build macOS DMG and directory targets. |
| `npm run build:all` | Build for macOS and Windows. |

```bash
cd electron
npm install
npm run build:win
```

The configured output directory is `neuropulse-ai/dist/`. The builder packages the backend, frontend, and assets, but does not bundle a Python interpreter or a prepared Python environment; a compatible Python runtime and backend dependencies must be available to the packaged app. The repository does not include a production deployment configuration for hosting the API remotely. Keep the backend on loopback unless authentication, access controls, transport security, and data protections are added.

</details>

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Backend does not start | Confirm Python 3.9+ is available, dependencies installed, and port `8765` is free; override with `NEUROPULSE_PORT` if needed. |
| Browser reports backend offline | Wait for model initialization, then check `http://127.0.0.1:8765/api/health` and the backend terminal output. |
| Notebook import errors | Activate the notebook environment and install the listed notebook dependencies; restart the Jupyter kernel afterward. |
| Dataset differs from expected | Check which CSV the notebook selected; it searches available runtime paths and may use a user-provided CSV instead of generating its fallback. |
| Electron cannot find backend | Confirm Python and backend dependencies are installed and that the desktop app can bind to the configured local port. |
| Ambient sound is silent | Enable audio from the sound dock; browsers require a user gesture before starting Web Audio. |

## Limitations

- Dataset records are synthetic and class-balanced; they are not a substitute for representative, consented, clinically governed data.
- The notebook and app train/evaluate on synthetic data. Reported prediction probabilities and metrics are educational outputs, not validated clinical conclusions.
- The desktop app has no user authentication, encryption-at-rest, multi-user access controls, or hardened remote deployment setup.
- The app's prior-visit lookup is based on a case-insensitive, trimmed participant-name match; it does not verify identity.
- The notebook's optional Ollama and public-tunnel paths require separate local/runtime setup. The tunnel path can expose the dashboard.
- No formal roadmap or clinical validation plan is included in the repository.

## FAQ

**Is this the real Stress-Predict dataset?**
No. Every value here is synthetic. The raw archive's folder layout was modeled on the open [Stress-Predict-Dataset](https://github.com/italha-d/Stress-Predict-Dataset); that is layout inspiration only.

**Can I use the model output or PDF reports clinically?**
No. Outputs are educational and not clinically validated. They are not diagnoses or medical advice.

**Why are the labels exactly 300/300?**
The generator builds six 100-row cohorts with balanced labels by construction, which is convenient for pipeline testing and says nothing about real prevalence.

**Does the app send data anywhere?**
By default, no: the backend binds to `127.0.0.1`, stores records in local SQLite (unencrypted), and the frontend autosaves drafts in browser `localStorage`. The notebook's optional Cloudflare tunnel cell is the exception — see [Security and privacy](#security-and-privacy).

**Where is the app source code?**
Inside `NeuroPulse_AI_Pathology_Pro_v9.zip`, under `neuropulse-ai/` after extraction. There is no root-level web service.

## Contributing

Issues and pull requests are welcome. Please keep the honesty rules intact: label synthetic data as synthetic, never present notebook/app metrics as clinical evidence, and do not add real participant data. README visuals are generated — see [`docs/README-MAINTENANCE.md`](docs/README-MAINTENANCE.md) before editing assets by hand.

## Author

**Muhammad Ayan Ali** ([@Ayyano](https://github.com/Ayyano))

Layout inspiration for the raw archive: the open [Stress-Predict-Dataset](https://github.com/italha-d/Stress-Predict-Dataset) by its respective authors. All data values in this repository are synthetic and generated for education and prototyping.

## License

No license file is included in this repository, so no license is granted by default. If you want to reuse this work, please ask the owner, Muhammad Ayan Ali ([@Ayyano](https://github.com/Ayyano)), first.

<div align="center">

<img alt="Footer: built to learn — synthetic data, honest labels. Muhammad Ayan Ali, educational and prototyping only, not a medical device" src="docs/assets/decorations/footer.svg?v=astonishing3" width="100%">

[⬆ Back to top](#stress-predict-dataset-by-ayano)

</div>
