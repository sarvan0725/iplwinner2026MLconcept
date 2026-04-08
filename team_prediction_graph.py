import matplotlib.pyplot as plt
import numpy as np

# IPL teams with their official colors
teams = ['MI', 'CSK', 'RCB', 'KKR', 'DC', 'RR', 'PBKS', 'SRH', 'GT', 'LSG']
colors = ['#004BA0', '#FDB913', '#EC1C24', '#3A225D', '#0078BC', 
          '#EA1A85', '#ED1B24', '#FF822A', '#1C2833', '#0DB9E5']

# Example prediction probabilities (replace with your model predictions)
predictions = np.random.rand(len(teams))
predictions = predictions / predictions.sum() * 100  # Convert to percentages

# Create bar chart
plt.figure(figsize=(12, 6))
bars = plt.bar(teams, predictions, color=colors, edgecolor='black', linewidth=1.5)

# Add value labels on bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{height:.1f}%', ha='center', va='bottom', fontweight='bold')

plt.xlabel('Teams', fontsize=12, fontweight='bold')
plt.ylabel('Win Probability (%)', fontsize=12, fontweight='bold')
plt.title('IPL 2025 Winner Prediction', fontsize=14, fontweight='bold')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
