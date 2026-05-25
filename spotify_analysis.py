import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv(
    r'C:\Users\Shatakshi\Downloads\spotify-2023.csv',
    encoding='latin1'
)

# Convert Streams Column to Numeric
df['streams'] = pd.to_numeric(df['streams'], errors='coerce')

# Create Scatter Plot
plt.figure(figsize=(10,6))

sns.scatterplot(
    x='danceability_%',
    y='streams',
    data=df,
    color='purple'
)

plt.title('Danceability vs Streams')
plt.xlabel('Danceability %')
plt.ylabel('Streams')

plt.show()