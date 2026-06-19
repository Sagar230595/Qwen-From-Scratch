import os
from pathlib import Path
import sys

project_name = "qwen_nano_scratch"

list_of_files = [

    # Core Infrastructure
    f"{project_name}/__init__.py",
    f"{project_name}/logger.py",
    f"{project_name}/exception.py",

    # Experimentation Ground
    "notebooks/01_data_and_tokenization.ipynb",
    "notebooks/02_model_architecture.ipynb",
    "notebooks/03_training_loop.ipynb",

    # Data Pipeline Components
    f"{project_name}/data/__init__.py",
    f"{project_name}/data/download.py",
    f"{project_name}/data/tokenizer.py",

    # Qwen 2.5 Model Architecture Stack
    f"{project_name}/model/__init__.py",
    f"{project_name}/model/attention.py",
    f"{project_name}/model/ffn.py",
    f"{project_name}/model/blocks.py",
    f"{project_name}/model/qwen_model.py",

    # Core Utilities and Operations
    f"{project_name}/utils/__init__.py",
    f"{project_name}/utils/helper.py",

    # Optimization and Training Pipelines
    f"{project_name}/train/__init__.py",
    f"{project_name}/train/trainer.py",

    # Operational Entrypoint Scripts
    f"{project_name}/pipeline/__init__.py",
    f"{project_name}/pipeline/trainer.py",
    f"{project_name}/pipeline/inference.py",

    "app.py",
    "requirements.txt",
    "setup.py",

    # Configurations
    "config/model.yaml",
    "config/schema.yaml"
]


for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)
    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as f:
            pass
    else:
        print(f"file is already present at: {filepath}")