import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Specifici calea directorului în care ai toate fișierele CSV
folder_path = 'D:\PROIECT LICENTA\AccSet_V3'  
output_folder = 'D:\PROIECT LICENTA\Plotuire Sinusoidale'  

# Listăm toate fișierele CSV din director
csv_files = [f for f in os.listdir(folder_path) if f.endswith('.csv')]

# Iterăm prin toate fișierele și le prelucrăm
for file in csv_files:
    # Citim fiecare fișier CSV
    file_path = os.path.join(folder_path, file)
    data = pd.read_csv(file_path)
    
    # Presupunem că fișierele au două coloane, pe care le redenumim generice
    columns = data.columns
    direction1 = data[columns[0]]
    direction2 = data[columns[1]]
    
    # Generăm timpul cu pas de 0.01 secunde
    num_samples = len(direction1)
    time = np.arange(0, num_samples * 0.01, 0.01)[:num_samples]
    
    # Reprezentare grafică pentru direction1
    plt.figure(figsize=(10, 6))
    plt.plot(time, direction1)
    plt.title(f'Accelerograma - Direcția 1 din {file}')
    plt.xlabel('Timp (secunde)')
    plt.ylabel('Accelerație (m/s^2)')
    plt.savefig(os.path.join(output_folder, f'{file}_direction1.png'))  # Salvare grafic
    plt.close()  # Închide plot-ul fără a-l afișa

    # Reprezentare grafică pentru direction2
    plt.figure(figsize=(10, 6))
    plt.plot(time, direction2)
    plt.title(f'Accelerograma - Direcția 2 din {file}')
    plt.xlabel('Timp (secunde)')
    plt.ylabel('Accelerație (m/s^2)')
    plt.grid(True)
    plt.savefig(os.path.join(output_folder, f'{file}_direction2.png'))  # Salvare grafic
    plt.close()  # Închide plot-ul fără a-l afișa

