# validate

- validate_extension.py: independent validator. Imports no project code, reads results/extension, the analysis receipt and results/freeze.json, runs 28 checks and 5 corruption tests, and writes results/extension-validation.json once.
- compare_rerun.py: compares results/rerun-1/extension with results/extension field by field and prints the maximum deviation and the verdict. Standard library only.
