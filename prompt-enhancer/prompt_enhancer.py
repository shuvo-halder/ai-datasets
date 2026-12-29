from datasets import load_dataset, concatenate_datasets, Features, Value

print("Loading existing + new datasets...")

# Existing
existing = load_dataset("shuvo-halder/prompt-enhancer", split="train")

# New high-quality datasets
alpaca = load_dataset("yahma/alpaca-cleaned", split="train")
dolly = load_dataset("llm-wizard/dolly-15k-instruction-alpaca-format", split="train")
prompt_refine = load_dataset("Kamran-56/prompt-refinement-dataset", split="train")

features = Features({
    "instruction": Value("string"),
    "input": Value("string"),
    "output": Value("string")
})

print("Formatting...")

def format_alpaca(ex):
    return {
        "instruction": str(ex["instruction"]).strip(),
        "input": str(ex["input"]).strip(),
        "output": str(ex["output"]).strip()
    }

def format_prompt_refine(ex):
    return {
        "instruction": "Transform the following simple prompt into a high-quality, detailed, professional prompt",
        "input": str(ex["input"]).strip(),
        "output": str(ex["output"]).strip()
    }

# Map
ds_alpaca = alpaca.map(format_alpaca, remove_columns=alpaca.column_names)
ds_dolly = dolly.map(format_alpaca, remove_columns=dolly.column_names)
ds_refine = prompt_refine.map(format_prompt_refine, remove_columns=prompt_refine.column_names)

# Cast
ds_alpaca = ds_alpaca.cast(features)
ds_dolly = ds_dolly.cast(features)
ds_refine = ds_refine.cast(features)
existing = existing.cast(features)

print("Combining...")
combined = concatenate_datasets([
    existing,
    ds_alpaca,
    ds_dolly,
    ds_refine
])

print(f"Before cleaning: {len(combined)}")

# Cleaning function
def is_clean(example):
    inst = example["instruction"] or ""
    out = example["output"] or ""
    inp = example["input"] or ""

    if len(out) < 40 or len(inst) < 8:
        return False
    if len(out) > 6000:
        return False
    if len(out.split()) < 6:
        return False
    if out.strip() == inst.strip():
        return False
    return True

combined = combined.filter(is_clean)
print(f"After filtering: {len(combined)}")

# Deduplication
seen = set()
def is_unique(ex):
    key = (ex["instruction"][:180] + "||" + ex["output"][:250])
    if key in seen:
        return False
    seen.add(key)
    return True

combined = combined.filter(is_unique)
print(f"After deduplication: {len(combined)}")

combined = combined.shuffle(seed=42)

print(f"\n✅ Final size: {len(combined)}")

# Split
split = combined.train_test_split(test_size=0.03, seed=42)
train_ds = split["train"]
test_ds = split["test"]

print(f"Train: {len(train_ds)} | Test: {len(test_ds)}")

# Upload (overwrite)
repo_id = "shuvo-halder/prompt-enhancer"
print(f"\nUploading to {repo_id}...")

train_ds.push_to_hub(repo_id, split="train")
test_ds.push_to_hub(repo_id, split="test")

print("\n✅ Done! Dataset updated.")
print(f"https://huggingface.co/datasets/{repo_id}")