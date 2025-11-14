# Project documentation — summary and how to run

Last updated: {date}

Table of contents
-----------------

- Quick project presentation
- How to run each repository
    - Global: virtual environment setup
    - Per-repository run instructions (placeholders)
- Technical details and key results
- Future work and improvements
- Links to each repository and further documentation

## Quick project presentation

Write a short overview of the overall internship project here (one paragraph). You can use material from the `internship_report_and_presentation` folder to summarize goals, scope, and highlights.

Suggested points to include:
- Overall objective
- Main technologies used
- Short list of the six related repositories

Repositories
------------

- https://github.com/LouisBrusset/ITER-autoencoder-for-labelling
- https://github.com/LouisBrusset/ITER-magnetics-diagnostic-analysis
- https://github.com/LouisBrusset/ITER-physical-parameters-with-SciNet
- https://github.com/LouisBrusset/ITER-transformers-for-tokamak-timeseries
- https://github.com/LouisBrusset/ITER-data-science-challenges
- https://github.com/LouisBrusset/ITER-pendulum-physics-autoencoder

## How to run each repository

This section contains a global subsection explaining how to create and activate a Python virtual environment that applies to all repositories, followed by per-repository run instructions (left as placeholders for you to fill).

### Global: virtual environment setup (Windows — PowerShell)

1. Open PowerShell and change to the repository folder you want to work with, for example:

```powershell
cd "C:\path\to\local\clone\of\<repository>"
```

2. Create a virtual environment (`.venv` recommended) and activate it:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Upgrade pip and install dependencies (each repo should have a `requirements.txt` or `pyproject.toml`):

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Notes:
- If you use GitHub Codespaces / WSL or macOS/Linux, adapt activation to `source .venv/bin/activate`.
- If a repository uses Conda or Docker, follow that repo's specific instructions instead.

### Per-repository run instructions (placeholders)

For each repository below, add the minimal commands and notes required to reproduce the main results (examples: dataset download, training script, evaluation, how to start notebooks). Leave the sections blank for now and fill them later.

- ITER-autoencoder-for-labelling
    - Description: 
    - Run steps:
        - 

- ITER-magnetics-diagnostic-analysis
    - Description:
    - Run steps:
        - 

- ITER-physical-parameters-with-SciNet
    - Description:
    - Run steps:
        - 

- ITER-transformers-for-tokamak-timeseries
    - Description:
    - Run steps:
        - 

- ITER-data-science-challenges
    - Description:
    - Run steps:
        - 

- ITER-pendulum-physics-autoencoder
    - Description:
    - Run steps:
        - 

## Technical details and key results

Use this section to document interesting technical choices, model architectures, training hyperparameters, evaluation metrics, notable plots, and short excerpts of results. Leave placeholders where you want to paste figures or tables.

- Technical choices:
    - 
- Architectures and parameters:
    - 
- Evaluation and key results:
    - 

## Future work and improvements

Describe what you would have liked to advance further, potential next experiments, limitations encountered, and suggestions for future contributors.

- Short-term improvements:
    - 
- Long-term research directions:
    - 

## Links and further documentation

Provide links to each repository's README, relevant notebooks, slides, or the full internship report.

- ITER-autoencoder-for-labelling — README/Notebooks: 
- ITER-magnetics-diagnostic-analysis — README/Notebooks: 
- ITER-physical-parameters-with-SciNet — README/Notebooks: 
- ITER-transformers-for-tokamak-timeseries — README/Notebooks: 
- ITER-data-science-challenges — README/Notebooks: 
- ITER-pendulum-physics-autoencoder — README/Notebooks: 

---

Fill the placeholders above with the concrete commands and notes for each repository. If you want, I can open each repository's README and propose a starter template for its run instructions.
