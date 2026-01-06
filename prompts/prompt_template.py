# prompts/prompt_template.py

def build_prompt(example, eos_token):
    return (
        "You are a SQL master expert capable of writing complex SQL query in MYSQL.\n"
        "### Task\n"
        f"Question: {example['question']}\n\n"
        "### Context\n"
        f"{example['schema']}\n\n"
        "### Answer\n"
        f"{example['sql']}\n\n"
        "### Explanation\n"
        f"{example['explanation']}\n"
        f"{eos_token}"
    )
