import pandas as pd

# Ensure all columns are shown and the output isn’t truncated
pd.set_option("display.max_columns", None)  # show every column
pd.set_option("display.width", 1000)  # wide enough to avoid line‑wraps
# (optional) show full content of each cell
pd.set_option("display.max_colwidth", None)

# Load the DataFrame from the CSV file
df = pd.read_csv("niah_prompts_sequential.csv")

# Show basic stats
print(f"Number of rows: {len(df)}")
print(f"Columns: {list(df.columns)}")

# Abridge long content: Truncate prompt and answer to first 100 characters
df_abridged = df.copy()
df_abridged["prompt"] = df_abridged["prompt"].str[:100] + "..."
df_abridged["answer"] = df_abridged["answer"].str[:100] + "..."

# Display the abridged DataFrame with all columns visible
print("\nAbridged DataFrame:")
print(df_abridged)
