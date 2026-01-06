import torch
from unsloth import FastLanguageModel
from data.schema import SCHEMA
import argparse



BASE_MODEL = "defog/sqlcoder-7b-2"  
LORA_PATH = "lora_model"             
MAX_SEQ_LENGTH = 2048
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"



def load_model():
    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name = BASE_MODEL,
        adapter_name = LORA_PATH,
        max_seq_length = MAX_SEQ_LENGTH,
        load_in_4bit = True,
    )

    FastLanguageModel.for_inference(model)
    return model, tokenizer



def generate_response(model, tokenizer, prompt, max_new_tokens=256):
    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=MAX_SEQ_LENGTH,
    ).to(DEVICE)

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=False,
            temperature=0.0,
            top_p=1.0,
        )

    return tokenizer.decode(outputs[0], skip_special_tokens=True)



def build_sql_prompt(question, schema):
    return f"""
You are a SQL master expert capable of writing complex SQL queries.

### Question
{question}

### Database Schema
{schema}

### Answer
"""



if __name__ == "__main__":
    model, tokenizer = load_model()
    parser = argparse.ArgumentParser(description="SQL LLM Inference")
    parser.add_argument(
        "--question",
        type=str,
        required=True,
        help="Natural language SQL question"
    )
    args = parser.parse_args()

    # QUESTION = "Find total sales per month"

    prompt = build_sql_prompt(args.question, SCHEMA)
    response = generate_response(model, tokenizer, prompt)

    print("\n================ MODEL OUTPUT ================\n")
    print(response)
