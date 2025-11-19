# Summary of work and implementation - Louis Brusset's Internship

Last updated: {17/11/2025}

Author: {Louis Brusset}

## 1. Short introduction

This work was carried out during a six-month internship in the Plasma Modeling & Analysis section at ITER between May 19, 2025, and November 14, 2025.
The goal was to open up avenues and ideas for restoring the physical parameters of a complex system using machine learning algorithms.

To do this, here is a presentation of the implemented code with instructions on how to use it and comments on its meaning and potential for improvement.

Thanks to this document, you will be able to understand the organization of the code, how to set up the environment, and how to run the experiments. To complete this, here is a link to download big Xarray Datasets used in the experiments: [SwissTransfer Link](https://www.swisstransfer.com/d/a38f5b7e-d2c8-4fe6-8c1b-eb45ec8b55d3) (available until 14/12/2025). But it's of course possible to regenerate the datasets using the provided code.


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
- Data exploration and visualization
- The useful file is `synthetic_forced_pendulum_scinet_ipynb`: begining of SciNet implementation on forced pendulum data and quick tests of dqtq creation function.

The `\src\physical_parameters_SciNet` contains:
- `\data_downloading`: Data loading and preprocessing scripts for magnetics diagnostics data from the FAIT-MAST database. Possible to choose between variable time-length sequences or fixed ones.
- `\ml_tools`: Machine learning tools and utilities for model training and evaluation.
- `\model`: The main implementation of the SciNet architecture adapted for the magnetics diagnostics data.
- `\utils`: Utility functions for data processing, model training, model evaluation, and visualization.
- `\model_instances`: Specific instances of the SciNet model for different experiments. There are organised by index like `nX_setting_***.py` and `nX_train_***.py`.


    

### ITER-transformers-for-tokamak-timeseries
#### Description:

This repository explores transformer architectures for synthetic pendulum + tokamak timeseries data, with some experiments on masked modeling and forecasting (mainly pendulum). I've been interested in the PatchTST architecture and the TimesFM architecture form the Huggingface transformers package ([TimesFM](https://huggingface.co/google/timesfm-2.5-200m-pytorch)).

#### Content:

In the `\notebooks` folder, you will find:
- Visualisation of the transformer architecture and components.
- Test of pretrained TimesFM model on synthetic data.
- Test of various input/ouput sizes for eqch pytorch modules to understand the architecture.

In the `\src\transformers_for_timeseries` folder, you will find:
- `\data_loading`: Synthetic pendulum data generation. For MAST data loading, please refer to the other repositories and copy-paste the data files.
- `\ml_tools`: Machine learning tools and utilities for model training and evaluation.
- `\model`: The main implementation of the SciNet architecture adapted with the TimesFM in the encoder as a new feature extractor.
- `\utils`: Utility functions for data processing, model training, model evaluation, and visualization
- `\config_and_scripts`: Settings with hyperparameters and training params.
    

### ITER-autoencoder-for-labelling
#### Description:

This last repository has been inspired by the work of UKAEA scientist Samuel Jackson with the MAST tokamak data: [MAST Autoencoder Anomaly Detection](https://github.com/samueljackson92/mast-signal-validation).

It contains the GUI tool developed with FastAPI to label timeseries data using an autoencoder for anomaly detection.

#### Content:

It's easy to use. After setting up the environment, just run:
```bash
make run
```
You will be able to:
- Load or create a dataset of timeseries data (under the format explainedin the README).
- Visualize the raw timeseries data.
- Train an autoencoder model to reconstruct the timeseries data.
- Visualize the reconstruction error to identify potential anomalies.
- Manually label the timeseries data as normal or anomalous using the GUI by circling the anomalous parts. The output labels will be downloaded in a CSV file.

For a new improvement, it would be interesting to add the possibility to load directly a latent representation from any model without retraining an autoencoder.

The directory `\notebooks` contains a script to build the `.npz` dataset from the Xarray datasets used in the other repositories, for any chosen variable-channels.

    
### Nota bene
In each repository, further detailed instructions on how to run the code and reproduce the results are provided in the respective README files.


## 5. Other information
### Cluster usage
I've used the ITER cluster for training some models, especially for the SciNet experiments. The used partition was titan (8 GPU available), and you can submit jobs using SLURM scripts.

It's also possible to use titan partition interactively with the command:
```bash
srun --partition=titan --gres=gpu:8 --cpus-per-task=4 --mem=16G --time=02:00:00 --pty bash
```

### Big datasets
The datasets used in the experiments are quite large (several GBs). To facilitate access, I've uploaded them to [SwissTransfer](https://www.swisstransfer.com/d/a38f5b7e-d2c8-4fe6-8c1b-eb45ec8b55d3) (available until 14/12/2025). You can download them and place them in the appropriate directories as specified in each repository's README file.

Two big datasets are provided:
- Magnetics diagnostics data from MAST tokamak (Xarray format, ~12.5GB).
- Selected shots from MAST tokamak with same timestamps for every shots (Xarray format, ~4.5GB).




## 6. Further ideas and improvements

This work can be extended and improved in many ways. Here are some ideas for further development:

### Short-term improvements:
- Decoder improvement in SciNet architecture:
    
    The encoder can reconstruct pretty well the physical parameters, but the decoder struggles to reconstruct the input data from the latent representation. Improving the decoder architecture or training procedure could enhance overall performance.
    
    Ideas to explore:
    - More complex decoder architectures (e.g., using attention mechanisms, LSTM or deconvolution layer). But this would increase the number of parameters and the training time. This would also be difficult to train without a loss of meaning trought the gradient flow.
    - Pretraining the decoder separately before joint training with the encoder.
    - Using a different loss function that better captures the reconstruction quality (e.g. time-patched MSE, perceptual loss, ??).
    - Data augmentation and preprocessing (e.g. normalization, noise addition) to have more samples and improve model robustness.

- Reconsider the use of transformers into the encoder:
    - The transformer architecture as a feature extractor in the SciNet encoder has benefits (various length for input timeseries, patches act like word in a sentence) and drawbacks (High dimensionality, loss of the meaningful informations). Moreover, the encoder alone without transformers seems to perform better in the current experiments.
    - If exists, try to find a transformers that takes as input the paramerters in the latentspace and reconstruct the timeseries data. This would be a good alternative to the decoder improvement (but probably more computationally expensive).

- Reconsider the use of MSCRED architecture for anomaly detection on magnetics diagnostics data with this ideas

    MSCRED is not only for short-term anomaly detection but can also be used for long-term anomalies. The current implementation focuses on short-term anomalies, because the size of the correlations windows are small (e.g., 10-60 time steps). To detect long-term anomalies (e.g. of the range of one shot time length), we could increase the size of the correlation windows to, for instance, the mean length of the shots (e.g., 2000-2500 time steps). This would allow the model to capture long-term dependencies and patterns in the data, potentially improving its ability to detect change in the physical parameter though the lifetime of the tokamak in a unsupervised way.

### Long-term research directions:
- To analyse the learned representations:
    
    Promising paper I didn't read entirely yet:
    [Representation Learning for Clustering via Building Consensus](https://arxiv.org/abs/2105.01289).

- To put into question the choice of the `Question` in ScinNet architecture in the contexte of tokamak timeseries.

    The beginig of idea I have was: If we fear to give to the network too much information about the physical parameters we want to learn, maybe we can give it only partial information. For example, instead of giving the exact timeseries, we could give a part of the trend-seasonality decomposition, or a smoothed version of the timeseries. This way, the network would have to infer the physical parameters from less direct information, potentially leading to more robust and generalizable representations.
    [Deep Neural Networks to Recover Unknown Physical Parameters from OscillatingTime Series](https://arxiv.org/abs/2101.03850).

    Regarding this topic, the python library `statsmodels` has a good implementation of STL decomposition that could be used to preprocess the timeseries data before feeding it into the SciNet architecture: [STL Decomposition in statsmodels](https://www.statsmodels.org/dev/examples/notebooks/generated/stl_decomposition.html).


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





