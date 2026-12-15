
import pandas as pd

# Load the SMS Spam Collection dataset
data = pd.read_csv(
    "data/SMSSpamCollection",
    sep="\t",
    header=None,
    names=["label", "message"],
    encoding="utf-8",
    quoting=3
)

# Display the first five records
print("FIRST FIVE MESSAGES")
print(data.head())

# Display dataset information
print("\nDATASET INFORMATION")
print(data.info())

# Display the number of messages
print("\nDATASET SHAPE")
print(data.shape)

# Count spam and ham messages
print("\nMESSAGE CATEGORY COUNTS")
print(data["label"].value_counts())

# Check missing values
print("\nMISSING VALUES")
print(data.isnull().sum())
