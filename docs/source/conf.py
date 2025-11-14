# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Internship-roadmap-Louis-Brusset'
copyright = '2025, Louis Brusset'
author = 'Louis Brusset'
release = '0.1'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'sphinx.ext.autodoc',   # automatically document code from docstrings
    'sphinx.ext.napoleon',  # support for Google and NumPy style docstrings
    'sphinx.ext.viewcode',  # add links to highlighted source code
    'myst_parser',          # support for Markdown files
    #"sphinx_pdf_generate",  # generate PDF output
]

myst_enable_extensions = [
    "tasklist",  # create checkboxes for task lists
    "colon_fence", # for code blocks with :::
]

templates_path = ['_templates']
exclude_patterns = []

master_doc = 'index'    # Set the master document to index.rst or index.md


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']


latex_engine = 'pdflatex'
latex_elements = {
    'papersize': 'a4paper',
    'pointsize': '10pt',
}