# data/dataset_builder.py
from datasets import Dataset
from prompts.prompt_template import build_prompt

def build_dataset(examples, tokenizer):
    def formatter(ex):
        return {
            "text": build_prompt(ex, tokenizer.eos_token)
        }

    ds = Dataset.from_list(examples)
    return ds.map(formatter,batched=False,num_proc=1)
