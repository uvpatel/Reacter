import pandas as pd

df = pd.read_json("hf://datasets/gavmac00/nextjs-app-docs/train.jsonl", lines=True)

df.to_csv("train.csv", index=False)