from datasets import load_dataset

dataset = load_dataset("AvinashRicky/CaptchaOCR-500K")

train_ds = dataset["train"]
val_ds = dataset["validation"]
test_ds = dataset["test"]

print(train_ds[0])