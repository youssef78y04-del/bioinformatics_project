import pandas as pd
import matplotlib.pyplot as plt
import os
from fastq_parser import get_read_lengths, get_average_quality

df = pd.read_csv("data/metadata.csv")

avg_lengths = []
avg_qualities = []

for sample in df["sample_id"]:
    لا
    # 🔥 يدور على _1 أو _2
    file1 = f"data/{sample}_1.fastq.gz"
    file2 = f"data/{sample}_2.fastq.gz"

    if os.path.exists(file1):
        filepath = file1
    elif os.path.exists(file2):
        filepath = file2
    else:
        print(f"❌ Missing file for {sample}")
        avg_lengths.append(0)
        avg_qualities.append(0)
        continue

    lengths = get_read_lengths(filepath)
    avg_len = sum(lengths) / len(lengths) if lengths else 0

    avg_q = get_average_quality(filepath)

    avg_lengths.append(avg_len)
    avg_qualities.append(avg_q)

df["avg_length"] = avg_lengths
df["avg_quality"] = avg_qualities

# رسم الطول
plt.figure()
for label, group in df.groupby("disease_type"):
    plt.scatter(group["sample_id"], group["avg_length"], label=label)

plt.xticks(rotation=45)
plt.xlabel("Sample")
plt.ylabel("Average Read Length")
plt.title("Read Length Comparison")
plt.legend()
plt.tight_layout()
plt.savefig("read_length_plot.png")

# رسم الجودة
plt.figure()
for label, group in df.groupby("disease_type"):
    plt.scatter(group["sample_id"], group["avg_quality"], label=label)

plt.xticks(rotation=45)
plt.xlabel("Sample")
plt.ylabel("Average Quality Score")
plt.title("Quality Score Comparison")
plt.legend()
plt.tight_layout()
plt.savefig("quality_plot.png")

print("Analysis complete. Plots saved.")