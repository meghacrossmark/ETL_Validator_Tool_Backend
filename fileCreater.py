import pandas as pd
import numpy as np

# File name and size configuration
file_name = "large_pipe_file.txt"
target_size_gb = 2.5  # Target file size in GB
rows_per_batch = 100_000  # Process in chunks to avoid memory issues

# Define column names and sample data generation
columns = ["ID", "Name", "Age", "Salary", "Department1", "Department2", "Department3", "Department4", "Department5", "Department6", "Department7", "Department8", "Department9"]
num_columns = len(columns)


# Function to generate a chunk of random data
def generate_data(rows):
    ids = np.arange(1, rows + 1)
    names = np.random.choice(["Alice", "Bob", "Charlie", "David", "Eve"], size=rows)
    ages = np.random.randint(20, 60, size=rows)
    salaries = np.random.randint(30000, 150000, size=rows)
    departments = np.random.choice(["HR", "IT", "Finance", "Sales", "Marketing"], size=rows)

    data = pd.DataFrame({
        "ID": ids,
        "Name": names,
        "Age": ages,
        "Salary": salaries,
        "Department": departments
    })
    return data


# Create file in chunks
with open(file_name, "w", encoding="utf-8") as f:
    f.write("|".join(columns) + "\n")

    file_size = 0
    while file_size < target_size_gb * (1024 ** 3):
        df = generate_data(rows_per_batch)
        df.to_csv(f, sep="|", index=False, header=False, mode="a")
        file_size = f.tell()  # Get current file size
        print(f"Generated {file_size / (1024 ** 3):.2f} GB so far...")

print("1.7GB pipe-separated file generated successfully!")
