import matplotlib.pyplot as plt
from middlebox.stats import load_stats

stats = load_stats()

forwarded = stats["forwarded"]
saved = stats["saved"]

labels = ["Forwarded Data", "Saved Data"]
values = [forwarded, saved]

plt.bar(labels, values)

plt.title("Bandwidth Savings using REET")

plt.xlabel("Traffic Type")
plt.ylabel("Bytes")

plt.show()