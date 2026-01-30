import pandas as pd
import matplotlib.pyplot as plt
import os

# Calea către fișierul CSV original
file_path = 'D:/PROIECT LICENTA/csvfinaldate_knn.csv'

# Verificăm dacă fișierul există
if os.path.exists(file_path):
    # Încărcăm datele din CSV
    data = pd.read_csv(file_path)
    
    # Selectăm coloanele care vor fi plotate (excludem primele două)
    columns_to_plot = data.columns[2:]
    
    # Creăm un grafic pentru fiecare coloană
    for col in columns_to_plot:
        plt.figure(figsize=(10, 6))
        plt.bar(range(len(data[col])), data[col], color='skyblue')
        plt.title(f'Bar Chart pentru {col}', fontsize=14)
        plt.xlabel('Intrări', fontsize=12)
        plt.ylabel('Valori', fontsize=12)
        plt.tight_layout()
        
        # Salvăm graficul în format PNG
        output_path = f'D:/PROIECT LICENTA/Charts/{col}_chart.png'
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        plt.savefig(output_path)
        plt.close()
        
    print(f"Graficele au fost generate și salvate în: D:/PROIECT LICENTA/Charts/")
else:
    print(f"Fișierul {file_path} nu există!")
