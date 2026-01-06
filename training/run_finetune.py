# training/run_finetune.py

from training.model_loader import load_model
from data.fewshot_examples import FEWSHOT_EXAMPLES
from data.dataset_builder import build_dataset
from training.trainer import train


MODEL_NAME = "defog/sqlcoder-7b-2"


def main():
    model, tokenizer = load_model(MODEL_NAME)

    dataset = build_dataset(
        examples=FEWSHOT_EXAMPLES,
        tokenizer=tokenizer
    )

    model = train(
        model=model,
        tokenizer=tokenizer,
        dataset=dataset,
        output_dir="outputs"
    )

    model.save_pretrained("lora_model")
    tokenizer.save_pretrained("lora_model")


if __name__ == "__main__":
    main()
