import os
import pandas as pd
import numpy as np
from scipy.fft import fft, fftfreq

#aici avem fisierul de unde luam datele
folder_path = 'D:\PROIECT LICENTA\AccSet_V3'  

#aici avem fisierul unde punem csv-ul pe care il obtinem
output_folder = 'D:\PROIECT LICENTA\CSV Rezultat'  

#nume fisier iesire
output_file = os.path.join(output_folder, 'rezultate_amplitudini_frecvente.csv')

#reprezinta lista cu rezultatele dupa ce le vom calcula
results = []

#frecventa de esantionare 100Hz pentru un pas de 0.01 secunde
sampling_rate = 100  

#aici practic accesez fisierele csv cu datele accelerogrameor
csv_files = [f for f in os.listdir(folder_path) if f.endswith('.csv')]

#functia frecventei fundamentale 
def calculate_fundamental_frequency(signal, sampling_rate):
    N = len(signal)  
    yf = fft(np.asarray(signal))  #aici aplic transformata fourier din biblioteca scipy.fft
    xf = fftfreq(N, 1 / sampling_rate)  #calcularea efectiva

    #frecventa fundamentala cea cu amplitudinea maxima
    idx = np.argmax(np.abs(yf[:N // 2]))  
    fundamental_frequency = np.abs(xf[idx])
    
    return fundamental_frequency

# Iterăm prin toate fișierele și calculăm frecvența fundamentală pentru fiecare direcție
for idx, file in enumerate(csv_files, start=1):
    #citirea fisierelor csv 
    file_path = os.path.join(folder_path, file)
    data = pd.read_csv(file_path)
    
    #convertirea pentru a putea folosi np
    columns = data.columns
    direction1 = np.asarray(data[columns[0]])  
    direction2 = np.asarray(data[columns[1]])  
    
    #calcularea amplitudinii maxime cu biblioteca np(gasita tot asa facand research)
    max_amplitude_direction1 = np.max(np.abs(direction1))
    max_amplitude_direction2 = np.max(np.abs(direction2))

    #calcularea frecventei fundamentale cu functia facuta mai sus
    fundamental_freq_direction1 = calculate_fundamental_frequency(direction1, sampling_rate)
    fundamental_freq_direction2 = calculate_fundamental_frequency(direction2, sampling_rate)
    
    #adaugarea rezultatelor in lista creata la inceput cu numele results
    results.append((idx, max_amplitude_direction1, max_amplitude_direction2, 
                    fundamental_freq_direction1, fundamental_freq_direction2))

#aici cream dataframeul cu rezultatele de care avem nevoie si a trebuit sa le calculam
df_results = pd.DataFrame(results, columns=['Index', 'Max Amplitudine 1', 'Max Amplitudine 2', 
                                            'Frecvență Fundamentală 1', 'Frecvență Fundamentală 2'])

#salvarea rezultatelor
df_results.to_csv(output_file, index=False)

print(f"Fișierul CSV cu amplitudinile și frecvențele fundamentale a fost creat în: {output_file}")
