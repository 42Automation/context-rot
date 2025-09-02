import pandas as pd

# Load the DataFrame from the CSV file
df = pd.read_csv("niah_prompts_sequential.csv")

# Show basic stats
print(f"Number of rows: {len(df)}")
print(f"Columns: {list(df.columns)}")

# Abridge long content: Truncate prompt and answer to first 100 characters
df_abridged = df.copy()
df_abridged["prompt"] = df_abridged["prompt"].str[:100] + "..."
df_abridged["answer"] = df_abridged["answer"].str[:100] + "..."

# Display the abridged DataFrame
print("\nAbridged DataFrame:")
print(df_abridged)
