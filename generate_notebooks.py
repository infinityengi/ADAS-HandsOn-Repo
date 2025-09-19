#!/usr/bin/env python3
import json, os
nb_minimal = {
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {},
      "source": ["# Notebook Title\n\nQuick-run cell and short description."]
    },
    {
      "cell_type": "code",
      "execution_count": None,
      "metadata": {},
      "outputs": [],
      "source": ["# Quick-run example (synthetic)\nimport numpy as np\nprint('minimal notebook')\n"]
    }
  ],
  "metadata": {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.10"}
  },
  "nbformat": 4,
  "nbformat_minor": 5
}

notebooks = [
  ("notebooks/01_foundations/lecture-01-pid-demo.ipynb", "PID demo"),
  ("notebooks/01_foundations/lecture-02-ml-basics.ipynb", "ML basics"),
  ("notebooks/02_perception/05_cnn_basics.ipynb", "CNN basics (FakeData)"),
  ("notebooks/02_perception/08_lidar_viz.ipynb", "LiDAR viz (synthetic)"),
  ("notebooks/03_localization/09_ekf_demo.ipynb", "EKF demo"),
  ("projects/ACC/notebooks/acc_demo.ipynb", "ACC demo"),
  ("projects/AEB/notebooks/aeb_pipeline.ipynb", "AEB pipeline"),
  ("projects/LKA/notebooks/lka_demo.ipynb", "LKA demo"),
]

for path, title in notebooks:
    d = os.path.dirname(path)
    os.makedirs(d, exist_ok=True)
    nb = dict(nb_minimal)
    nb['cells'][0]['source'] = [f"# {title}\n\nQuick-run example."]
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=2)
print('Created minimal notebooks.')
