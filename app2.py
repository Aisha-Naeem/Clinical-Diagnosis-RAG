import pandas as pd
df = pd.read_csv("chunks_with_embeddings.csv")
df['chunk_length'] = df['chunks'].apply(lambda x: len(x.split()))
print(df['chunk_length'].describe())