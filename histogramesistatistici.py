import pandas as pd
import matplotlib.pyplot as plt
import os

file_path = 'D:\PROIECT LICENTA\csvfinaldate.csv'                  #de unde laum si unde punem datele ,cele doua foldere  
output_folder = 'D:/PROIECT LICENTA/PloturiHistograme'  

data = pd.read_csv(file_path) #incarcam datele

#cele 5 coloane de care avem nevoie sa facem histograme
columns_of_interest = ['no_story', 'b_Hieght', 'b_st', 'FbXmax', 'FbYmax', 'py', 'assembling_time']

# ce inseamna fiecare coloana
column_labels = {
    'no_story': 'Număr de etaje',
    'b_Hieght': 'Înălțimea clădirii (m)',
    'b_st': 'Diametrul stâlpilor de susținere (m)',
    'FbXmax': 'Forta taietoare de baza maxima pe directia X (kN)',
    'FbYmax': 'Forta taietoare de baza maxima pe directia Y (kN)',
    'py': 'Încărcarea uniform distribuită (kN/m)',
    'assembling_time': 'Timpul de asamblare (ore)'
}

#histograme ,valori minime si valori maxime pe care le punem direct in fisier ,nu stam sa afisam 

for column in columns_of_interest:
    #se calculeaza minim maxim si media
    min_value = data[column].min()
    max_value = data[column].max()
    mean_value = data[column].mean()
    
    #calculare procente pentru valori minime/maxime 
    total_count = len(data[column])
    min_percentage = (data[column] == min_value).sum() / total_count * 100
    max_percentage = (data[column] == max_value).sum() / total_count * 100
    
    #histograma
    plt.figure(figsize=(8, 6))
    plt.hist(data[column], bins=20, edgecolor='black')
    plt.title(f'Histogramă - {column_labels[column]}')
    plt.xlabel(column_labels[column])
    plt.ylabel('Numar cladiri')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.savefig(os.path.join(output_folder, f'{column}_histograma.png'))
    plt.close()  
    
    #grafic valori minime/maxime
    plt.figure(figsize=(10, 6))
    plt.bar(['Minim', 'Medie', 'Maxim'], [min_value, mean_value, max_value], color=['blue', 'green', 'red'])
    plt.title(f'Valori pentru {column_labels[column]}')
    plt.ylabel(column_labels[column])
    plt.savefig(os.path.join(output_folder, f'{column}_valori_min_med_max.png'))
    plt.close() 
    
    #grafic procentaj cladiri valori minime si maxime
    plt.figure(figsize=(10, 6))
    plt.bar(['% Clădiri cu valoare minimă', '% Clădiri cu valoare maximă'], [min_percentage, max_percentage], color=['purple', 'orange'])
    plt.title(f'Procentaje pentru {column_labels[column]}')
    plt.ylabel('Procentaj (%)')
    plt.savefig(os.path.join(output_folder, f'{column}_procentaj_min_max.png'))
    plt.close()  
