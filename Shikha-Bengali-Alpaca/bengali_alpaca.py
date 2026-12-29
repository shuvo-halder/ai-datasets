from datasets import load_dataset, concatenate_datasets, Features, Value

print("Loading datasets...")

try:
    existing = load_dataset("shuvo-halder/shikha-bengali-alpaca", split="train")
    print(f"Existing dataset: {len(existing)}")
except Exception as e:
    print("Existing dataset not found or error:", e)
    existing = None

# 2. New datasets
new_datasets = [
    "iamshnoo/alpaca-cleaned-bengali",
    "abubakar-siddik/bangla-alpaca",
    "BanglaLLM/bangla-alpaca",
    "BanglaLLM/bangla-alpaca-orca",
]

loaded = []
if existing is not None:
    loaded.append(existing)

for name in new_datasets:
    try:
        print(f"Loading {name}...")
        ds = load_dataset(name, split="train")
        print(f"  → {len(ds)} examples")
        loaded.append(ds)
    except Exception as e:
        print(f"  Failed: {e}")

print(f"\nTotal datasets loaded: {len(loaded)}")

# Features
features = Features({
    "instruction": Value("string"),
    "input": Value("string"),
    "output": Value("string")
})

def format_example(ex):
    return {
        "instruction": str(ex.get("instruction", "")).strip(),
        "input": str(ex.get("input", "")).strip(),
        "output": str(ex.get("output", "")).strip()
    }

print("Formatting...")
formatted = []
for ds in loaded:
    ds = ds.map(format_example, remove_columns=ds.column_names)
    ds = ds.cast(features)
    formatted.append(ds)

print("Combining...")
combined = concatenate_datasets(formatted)
print(f"Before cleaning: {len(combined)}")

# Cleaning
def is_clean(example):
    inst = example["instruction"] or ""
    out = example["output"] or ""
    
    if len(out) < 30 or len(inst) < 5:
        return False
    if len(out) > 5000:
        return False
    if len(out.split()) < 5:
        return False
    if out.strip() == inst.strip():
        return False
    
    # Bengali check
    bengali_chars = sum(1 for c in out if '\u0980' <= c <= '\u09FF')
    if bengali_chars < 8:
        return False
    
    return True

combined = combined.filter(is_clean)
print(f"After filtering: {len(combined)}")

# Deduplication
seen = set()
def is_unique(ex):
    key = (ex["instruction"][:150] + "||" + ex["output"][:200])
    if key in seen:
        return False
    seen.add(key)
    return True

combined = combined.filter(is_unique)
print(f"After deduplication: {len(combined)}")

combined = combined.shuffle(seed=42)
print(f"\n✅ Final size: {len(combined)}")

# Split
split = combined.train_test_split(test_size=0.02, seed=42)
train_ds = split["train"]
test_ds = split["test"]

print(f"Train: {len(train_ds)} | Test: {len(test_ds)}")

# Upload (same repo - will upgrade)
repo_id = "shuvo-halder/shikha-bengali-alpaca"
print(f"\nUploading upgraded dataset to {repo_id}...")

train_ds.push_to_hub(repo_id, split="train")
test_ds.push_to_hub(repo_id, split="test")

print(f"\n✅ Upgrade complete!")
print(f"https://huggingface.co/datasets/{repo_id}")