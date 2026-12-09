# Automated simulation tests

Run from the repository root:

```bash
python -m unittest discover -s tests -v
```

The suite checks the four educational simulations for representative normal
conditions, abnormal conditions, calculations, and invalid inputs.

All test inputs are synthetic. Passing these software tests does not establish
hardware integration, sensor accuracy, vehicle validation, field performance,
or safety certification.
