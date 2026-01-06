# training/trainer.py
from trl import SFTTrainer
from transformers import TrainingArguments
from unsloth import is_bfloat16_supported

def train(model, tokenizer, dataset, output_dir):
    trainer = SFTTrainer(
        model=model,
        tokenizer=tokenizer,
        train_dataset=dataset,
        dataset_text_field="text",
        args=TrainingArguments(
            per_device_train_batch_size=2,
            gradient_accumulation_steps=4,
            num_train_epochs=50,
            learning_rate=2e-4,
            fp16=not is_bfloat16_supported(),
            bf16=is_bfloat16_supported(),
            logging_steps=1,
            output_dir=output_dir,
            dataloader_num_workers=0, 
            report_to="none",
        ),
    )

    trainer.train()
    return model
