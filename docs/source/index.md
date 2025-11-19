# Summary of work and implementation - Louis Brusset's Internship

Last updated: {17/11/2025}

Author: {Louis Brusset}

## 1. Short introduction

This work was carried out during a six-month internship in the Plasma Modeling & Analysis section at ITER between May 19, 2025, and November 14, 2025.
The goal was to open up avenues and ideas for restoring the physical parameters of a complex system using machine learning algorithms.

To do this, here is a presentation of the implemented code with instructions on how to use it and comments on its meaning and potential for improvement.


## 2. Table of contents

1. [Short introduction](#short-introduction)
2. [Table of contents](#table-of-contents)
3. [Overview of how it works](#overview-of-how-it-works)
4. [Use by repository and content](#use-by-repository-and-content)
5. [Other information](#other-information)
6. [Further ideas and improvements](#further-ideas-and-improvements)
7. [License](#license)
8. [Author](#author)
9. [Acknowledgments](#acknowledgments)


## 3. Overview of how it works

### A. Different repositories

All the code developed during this internship is organized into six different repositories on [GitHub](https://github.com/LouisBrusset/). Below is a brief overview of each repository and its purpose. The list has been ordered by creation date:

- [ITER-data-science-challenges](https://github.com/LouisBrusset/ITER-data-science-challenges)

    This first is not linked with the project but contains some answers to data science challenges that were useful to get started.

- [ITER-pendulum-physics-autoencoder](https://github.com/LouisBrusset/ITER-pendulum-physics-autoencoder)

    This one tries to explore some way to use autoencoders to learn physical parameters on a simple pendulum dataset.

- [ITER-magnetics-diagnostic-analysis](https://github.com/LouisBrusset/ITER-magnetics-diagnostic-analysis)

    This one was the begining of the main project, exploring magnetics diagnostics data from tokamaks and try to implemente MSCRED, SciNet, Iterative VAE architectures.

- [ITER-physical-parameters-with-SciNet](https://github.com/LouisBrusset/ITER-physical-parameters-with-SciNet)

    This one aims to leverage the SciNet architecture to predict physical parameters from the processed diagnostic data (magnetics + pendulum).

- [ITER-transformers-for-tokamak-timeseries](https://github.com/LouisBrusset/ITER-transformers-for-tokamak-timeseries)

    This one explores transformer architectures for tokamak timeseries data, with some experiments on masked modeling and forecasting (mainly pendulum).

- [ITER-autoencoder-for-labelling](https://github.com/LouisBrusset/ITER-autoencoder-for-labelling)

    This last repo focuses on the creation of a GUI with FastAPI to label timeseries data using an autoencoder for anomaly detection.

## B. Code organization

The code in the two first repositories is organised in notebooks, while the code in the other repositories is mainly organised in scripts and modules. Each repository contains a README file with more detailed instructions on how to run the code and reproduce the results. 

## C. Environment setup

To ensure reproductibility, each repository rely on a different Python virtual environment. The recommended way to set up the environment is to use `uv` and to install the dependencies listed in the `pyproject.toml` files.

Here is a general outline of the steps to set up the environment for each repository:

1. Install Python 3.11 (recomended) from [python.org](https://www.python.org/downloads/release/python-31114/).
    
    And isntall `uv` if you don't have it yet:

    ```bash
    pip install --upgrade pip
    pip install pipx
    pipx ensurepath
    pipx install uv

    pipx --version
    uv --version
    ```

    NB: Python 3.11 is recommended to ensure compatibility with all dependencies used in the repositories (e.g. PyTorch).

2. Clone the repository from GitHub into your local machine:

    ```bash
    cd <desired_parent_folder>
    git clone <repository_url>
    ```

3. Create and activate a virtual environment using `uv`:

    ```bash
    uv venv --python 3.11
    source .venv/bin/activate   # macOS/Linux
    source .venv/Scripts/activate  # Bash on Windows
    .venv\Scripts\Activate.ps1  # PowerShell on Windows
    ```

4. Install the dependencies using `uv`:

    ```bash
    uv pip install -e .
    ```

5. (Optional) Install the dev dependencies:


    ```bash
    uv pip install -e .[dev]
    ```
    To perform development actions or run tests.


### D. Running the code
#### Jupyter Notebooks
If you want to run the notebooks, you can start Jupyter Lab or Jupyter Notebook from the activated virtual environment or download the corresponding module in VSCode.

#### Python scripts
Python scripts can be run directly from the activated virtual environment using the `uv run <script_name.py>` command.

Each submodules have two important files:

- `settings_***.py`: contains all the hyperparameters and settings for the experiments.
- `train_***.py`: contains the main training or execution loop.

NB: When many setting_files are available, one has to import the good one in every files that use it.

## 4. Use by repository and content
### ITER-data-science-challenges
#### Description:
This repository contains code for various data science challenges from this repository: https://github.com/Simon-McIntosh/data-science-challenges

#### Content:
This code isn't directly linked to the main project but was useful to get started.
    


### ITER-pendulum-physics-autoencoder
#### Description:
This repository contains test of various architectures (mainly autoencoders) to learn physical parameters on a simple pendulum dataset. It's a preliminary work to get familiar with physics-informed machine learning.

#### Content:
In the notebooks, you will find:
- Data generation and visualization of a simple pendulum system.
    - Creation of a dataset of pendulum trajectories with varying lengths and initial conditions.
    - Creation of pendulum trajectories from simple, double and damped and nondamped pendulums.
- Implementation of autoencoder architectures to learn latent representations.
    - Hamiltonian Neural Networks (HNN)
    - invertible Autoencoders with normalizing flows
    - latent ODE autoencoders
    - Physics-informed autoencoders



### ITER-magnetics-diagnostic-analysis
#### Description:
This repository corresponds to the beginning of the main project, exploring magnetics diagnostics data from tokamaks and trying to implement MSCRED, SciNet, Iterative VAE architectures.

#### Content:
In the `\notebooks` folder, you will find:
- An exploration subfolder with the metadata opening and visualization of the magnetics diagnostics data from MAST tokamak.
- An experiment subfolder with various experiments on:
    - Test and implementation of MSCRED architecture for anomaly detection on magnetics diagnostics data.
    - Implementation of Iterative VAE architecture for anomaly detection on magnetics diagnostics data.
    - Implementation of SciNet architecture for learning physical parameters from pendulum data.
    - EFIT data loading and visualization.
    - Trend-seasonality decomposition of magnetics diagnostics data using STL decomposition. Beginning of study.

In the `\src\magnetics_diagnostic_analysis` folder, you will find:
- Data loading and preprocessing scripts for magnetics diagnostics data from the FAIT-MAST database.
- Machine learning tools and utilities for model training and evaluation.
- The main implementation of the MSCRED architecture.
- The main implementation of the Iterative VAE architecture.
- The main implementation of the SciNet architecture. 

In each submodules, find:
    - `settings_*****.py`: contains all the hyperparameters and training settings.
    - `train_*****.py`: contains the dataloader creation and the main training loop.
    - `\utils`: contains utility functions for data processing, model evaluation, and visualization.
    - `\models`: contains the model architectures and related components.



### ITER-physical-parameters-with-SciNet
#### Description:
This repository aims to leverage the SciNet architecture to predict physical parameters from the processed diagnostic data (magnetics + pendulum). It's an extension of the previous work on SciNet to test more possibilities.

#### Content:
The `\notebooks` folder contains:
- Data exploration and visualization f
- The

    

### ITER-transformers-for-tokamak-timeseries
#### Description:

This repository contains code for various data science challenges from this repository: https://github.com/Simon-McIntosh/data-science-challenges

#### Content:

This code isn't directly linked to the main project but was useful to get started.

    

### ITER-autoencoder-for-labelling
#### Description:

This repository contains code for various data science challenges from this repository: https://github.com/Simon-McIntosh/data-science-challenges

#### Content:

This code isn't directly linked to the main project but was useful to get started.

    
### Nota bene
In each repository, further detailed instructions on how to run the code and reproduce the results are provided in the respective README files.


## 5. Other information
### Cluster usage





## 6. Further ideas and improvements

This work can be extended and improved in many ways. Here are some ideas for further development:

### Short-term improvements:
    - Decoder improvement in SciNet architecture.
    - 
    - 
### Long-term research directions:
    - 



## 7. License

This project is licensed under licenses specified in each repository.

Code can be freely used with attribution to the author.

## 8. Author

**Louis Brusset**
- Email: [louis.brusset@etu.minesparis.psl.eu](mailto:louis.brusset@etu.minesparis.psl.eu)
- Organization (may 2025 - nov 2025): ITER Organization (IO)
- Institution (sept 2023 - sept 2027): École Nationale Supérieure des Mines de Paris

## 9. Acknowledgments

- ITER Organization for providing the internship opportunity
- Simon McIntosh and the Plasma Modeling & Analysis section for supervision and guidance
- MAST team for data access and support (expecially UKAEA scientist [Mr. Samuel Jackson](https://scholar.google.com/citations?user=1936RLMAAAAJ&hl=en))
- École des Mines de Paris for academic supervision and providing knowledge





