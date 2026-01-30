import pandas as pd
import numpy as np
import os
import pickle
from SALib.analyze.morris import analyze
from SALib.sample.morris import sample 

from matplotlib.pylab import subplots, show
import matplotlib.pyplot as plt

file_path_raw = 'D:/PROIECT LICENTA/csvfinaldate_24features.csv' #cale fisier si incarcare date

data_raw = pd.read_csv(file_path_raw)


columns_to_analyze = data_raw.columns[:23]  #doar primele 23,al 24 lea este targetul
data_values_raw = data_raw.iloc[:, :23]     #doar valorile de la primele 23

param_bounds = []
for col in columns_to_analyze:
    col_min = data_values_raw[col].astype(float).min()  #convertirea float
    col_max = data_values_raw[col].astype(float).max()
    param_bounds.append((col_min, col_max))

problem = {
    'num_vars': len(columns_to_analyze),  #cati parametrii avem
    'names': list(columns_to_analyze),   #numele parametrilor
    'bounds': param_bounds               #limite pentru parametrii
}

#inputs va fi generat de morris cu functia sample in functie de problem()
numartraiectorii = 15
numarnivele = 6

#se seteazaza aici inputs conform nrtraiectorii si numarde nivele
inputs = sample(problem,numartraiectorii,numarnivele);

#normalizez inputs sigmoid

norminputs = 1 / (1 + np.exp(-inputs))

norminputs_df = pd.DataFrame(norminputs, columns=columns_to_analyze)

#le introduc in modelul meu deja antrenat ,cel mai bun(knn sau random forest) si obtin un set de y,pentru ficeare input am un  y

model_file_path = 'trained_model.pkl'

# Încărcarea modelului antrenat
with open(model_file_path, 'rb') as model_file:
    loaded_model = pickle.load(model_file)

print("Modelul a fost încărcat cu succes.")

outputs = loaded_model.predict(norminputs_df)

#biblioteca pickle ,salvez modelul antrenat intr-un pickle,am scriptul de antrenare,salvez modelul intr-un pickle,citesc modelul antrenat si bag datele mele y



print("Doing Morris Sensitivity Analysis for Feature Importance")
results = analyze(
    problem,
    inputs,                   #inputs dinainte de normalizare
    outputs,              #seturile de y 
    conf_level=0.95,
    print_to_console=True
)


fig, ax = subplots()
ax.scatter(results['mu_star'], results['sigma'])
for j in range(problem['num_vars']):
    ax.annotate(problem['names'][j], (results['mu_star'][j], results['sigma'][j]))
ax.set_title("Sensitivity Analysis for Features Importance")
ax.set_xlabel("mu_star (mean elementary effect)")
ax.set_ylabel("sigma (standard deviation)")

fig.savefig("analiza_moris.png")


output_path = os.path.join(os.getcwd(), "analiza_moris.png")
plt.savefig(output_path, dpi=300, bbox_inches='tight')

show()
