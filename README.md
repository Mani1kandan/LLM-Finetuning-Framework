LLM SQL Fine-tuning Framework (Unsloth + LoRA)

This project fine-tunes a SQL generation LLM using Unsloth + LoRA and provides a clean inference pipeline that accepts natural language questions and outputs SQL queries.

### Project Structure

llm-finetuning-framework/
├── data/
│   ├── dataset_builder.py     # Builds HuggingFace dataset
│   ├── fewshot_examples.py    # Few-shot training samples
│   └── schema.py              # Database schema (used in train + inference)
│
├── training/
│   ├── model_loader.py        # Loads base model + LoRA
│   ├── trainer.py             # Training logic
│   └── run_finetune.py        # Entry point for fine-tuning
│
├── inference/
│   ├── predict.py             # Inference script (CLI-based)
│
├── prompts/
│   └── prompt_template.py     # SQL prompt template
│
├── lora_model/                # Final LoRA adapter (USE THIS FOR INFERENCE)
│
├── outputs/
│   └── checkpoint-150/        # Training checkpoints (NOT for inference)
│
├── requirements.txt
└── README.md

### Launch WSL
🐧 Environment Setup (WSL – Recommended)
Important: Unsloth + CUDA works best on Linux / WSL, not native Windows.



wsl
(Optional – choose a distro)


wsl -d Ubuntu-24.04

### Verify GPU Access

nvidia-smi
If GPU is visible → ready.

### Install Dependencies

pip install -r requirements.txt

### Base Model Configuration
Base Model
Defined in training/run_finetune.py:


MODEL_NAME = "defog/sqlcoder-7b-2"
# IMPORTANT

Use the same base model for:

Training

Inference

Do NOT change base model after fine-tuning.

### Database Schema
Schema is defined once and reused everywhere.


data/schema.py
# Example:


SCHEMA = """
CREATE TABLE linkedin_filtered_data (
  company_name TEXT,
  founded_year TEXT,
  industry TEXT
);
"""
 Used in:

Training

Prompt construction

Inference

### Training the Model
Run Fine-tuning

python -m training.run_finetune
What Happens
LoRA adapters are trained

Final adapter saved to:

text
Copy code
lora_model/
# Which Folder to Use?
Folder	Purpose
outputs/checkpoint-*	 Training-only
lora_model/	 Inference-ready model

# Always use lora_model/ for prediction

# Inference (Prediction)
Run Inference

python -m inference.predict --question "List all companies founded before 2000"
Inference Flow
Load base model

Attach LoRA adapter

Inject schema

Generate SQL

Example Output

SELECT company_name
FROM linkedin_filtered_data
WHERE CAST(founded_year AS INTEGER) < 2000;

# Faster Inference (Model Caching)
To avoid reloading model every time:

python
Copy code
# inference/model_cache.py
_model = None
_tokenizer = None

def get_model():
    global _model, _tokenizer
    if _model is None:
        _model, _tokenizer = load_model()
    return _model, _tokenizer
Usage:


from inference.model_cache import get_model
model, tokenizer = get_model()

 Reduces inference latency significantly.

# Prompt Customization

prompts/prompt_template.py
