import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Citește datele din fișierul Excel
file_path = 'D:/PROIECT LICENTA/EXCELUL MARE/Excel Scenarii.xlsx'  
sheet_name = 'Sheet1'  
data = pd.read_excel(file_path, sheet_name=sheet_name)

# Calculăm 1 - R² pentru antrenare și testare
data['1-R2_antrenare'] = 1 - data['R2_antrenare']
data['1-R2_testare'] = 1 - data['R2_testare']

# Setăm markere și culori diferite pentru fiecare scenariu
markers = ['o', 's', 'D', '^', 'v', '<', '>', 'p', '*', 'X', 'h', 'd', '|', '_', '+', 'x', '8', 'P']
colors = plt.cm.viridis(np.linspace(0, 1, len(data)))  


# Scatter plot pentru ANTRANARE
plt.figure(figsize=(10, 6))
for i, scenario in enumerate(data['Set Features']):
    plt.scatter(data['1-R2_antrenare'][i], data['MAE_antrenare'][i], 
                color=colors[i], marker=markers[i % len(markers)], s=100, label=scenario)

plt.title('Performanțe pe seturile de antrenare', fontsize=14)
plt.xlabel('1 - R²', fontsize=12)
plt.ylabel('MAE', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(loc='best', fontsize=8, bbox_to_anchor=(1.05, 1), borderaxespad=0.)  # Diminuăm fontsize la 8
plt.tight_layout()
plt.savefig('D:/PROIECT LICENTA/scenarii_scatter_train.png', dpi=300, bbox_inches="tight")
plt.show()

# Scatter plot pentru TESTARE
plt.figure(figsize=(10, 6))
for i, scenario in enumerate(data['Set Features']):
    plt.scatter(data['1-R2_testare'][i], data['MAE_testare'][i], 
                color=colors[i], marker=markers[i % len(markers)], s=100, label=scenario)

plt.title('Performanțe pentru seturile de testare', fontsize=14)
plt.xlabel('1 - R²', fontsize=12)
plt.ylabel('MAE', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(loc='best', fontsize=8, bbox_to_anchor=(1.05, 1), borderaxespad=0.)  # Diminuăm fontsize la 8
plt.tight_layout()
plt.savefig('D:/PROIECT LICENTA/scenarii_scatter_test.png', dpi=300, bbox_inches="tight")
plt.show()

