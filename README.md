# Roadmap of work completed — Documentation build instructions

Short description
-----------------

This repository contains Sphinx documentation for a roadmap of my internship work with ITER. The generated build artifacts (HTML and LaTeX) are available under `docs/build/`.

This README explains how to install the minimal dependencies and how to build the HTML and the PDF versions of the documentation on Windows (PowerShell / CMD).

Table of contents
-----------------

- [Dependencies](#dependencies)
- [Build HTML](#build-html)
- [Build PDF (LaTeX)](#build-pdf-latex)
- [Troubleshooting and logs](#troubleshooting-and-logs)


## Dependencies

Minimal dependencies you will need to build the documentation:

- Python 3 and pip
- Sphinx (Python package)
- A TeX distribution that provides `pdflatex` (MiKTeX or TeX Live)
- (Optional) Perl + `latexmk` if you want to use the `make.bat` that calls `latexmk` — note: `latexmk` is a Perl script and needs a Perl interpreter on Windows (e.g. Strawberry Perl).

Recommended installation steps (Windows / PowerShell)

1. Install Python 3: https://www.python.org/downloads/
2. Create and activate a virtual environment form project root (optional but recommended):

```powershell
python -m venv .venv
source .venv/Script/activate
```

3. Install Python dependencies (from project root):

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

This repository includes a minimal `requirements.txt` listing the Python-side tools (Sphinx).

4. Install a TeX distribution (optional, if you want to get `pdflatex`):

    - MiKTeX (Windows): https://miktex.org/download
        - MiKTeX includes `pdflatex`. If `latexmk` is missing you can install the `latexmk` package through MiKTeX Console (Packages).
        - MiKTeX docs: https://miktex.org/howto

    - Alternative: TeX Live (https://www.tug.org/texlive/)

5. (Optional) If you want to use `latexmk` (the `make.bat` in `docs/build/latex` calls it): install a Perl interpreter such as Strawberry Perl:

    - Strawberry Perl: https://strawberryperl.com/

Notes:
- If you cannot install new software due to administrative restrictions, you can still build the PDF using the `pdflatex` executable directly (see below). You do not need Perl for that.

## Build HTML

To build the HTML documentation (Sphinx), use the `make.bat` that Sphinx generated in the `docs/` folder.

From the project root (PowerShell):

```powershell
cd "$(Resolve-Path .)\docs"
.\make.bat html
```

Or from CMD:

```cmd
cd docs
make.bat html
```

The generated HTML will be under `docs/build/html/` (open `index.html` in your browser).

## Build PDF (LaTeX)

Sphinx generates LaTeX sources under `docs/build/latex/`. There are two ways to create the PDF from those files.

### Option A — recommended if `latexmk` is installed

1. Change to the latex build folder:

```powershell
cd "C:\Users\<you>\...\docs\build\latex"
```

2. Run the generated `make.bat` with the `all-pdf` target (this uses `latexmk`):

```powershell
cmd /c ".\make.bat all-pdf"
```

This will call `latexmk -pdf` and produce `"Project-name".pdf`.

### Option B — manual build using `pdflatex` (no Perl required)

If you cannot install Perl or `latexmk`, use `pdflatex` directly. This requires that `pdflatex.exe` is available (MiKTeX or TeX Live). If `pdflatex` is not on your PATH you can call it by its full path.

1. Find `pdflatex`:

```powershell
where.exe pdflatex
# or in PowerShell
(Get-Command pdflatex -ErrorAction SilentlyContinue).Path
```

And note the path if it's not on your PATH environment variable.

2. Run pdflatex (use the full path if not on PATH). From `docs/build/latex` run:

```powershell
& 'C:\path\to\pdflatex.exe' -interaction=nonstopmode internship-roadmap-louis-brusset.tex


# Then run pdflatex two more times to resolve references
& 'C:\path\to\pdflatex.exe' -interaction=nonstopmode internship-roadmap-louis-brusset.tex
& 'C:\path\to\pdflatex.exe' -interaction=nonstopmode internship-roadmap-louis-brusset.tex
```

After this the PDF (`"Project-name".pdf`) should be in the same folder.



## Troubleshooting and logs

- If a command fails, inspect the LaTeX log file `"Project-name".log` in `docs/build/latex/` and search for `Error`, `Undefined control sequence`, or `Missing file`.
- Common causes:
  - missing LaTeX packages (MiKTeX can install packages on demand if allowed; otherwise install with MiKTeX Console or ask your admin)
  - missing images or wrong image format (pdflatex supports PNG/JPG/PDF; EPS needs conversion or use latex->dvips)
  - encoding issues (Sphinx usually sets UTF-8 correctly)
