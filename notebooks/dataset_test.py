from datasets import load_dataset

print("Loading HotpotQA dataset...")

dataset = load_dataset(
    "hotpotqa/hotpot_qa",
    "fullwiki",
    split="train[:200]"
)

print("\nDataset loaded successfully!")
print("Total samples:", len(dataset))

print("\nSample question:")
print(dataset[0]["question"])

print("\nContext structure example:")
print(dataset[0]["context"]["sentences"][0][:2])