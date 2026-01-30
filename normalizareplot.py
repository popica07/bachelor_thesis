import pandas as pd
import matplotlib.pyplot as plt

# Încarcă fișierele CSV
df_raw = pd.read_csv(r'D:\PROIECT LICENTA\csvfinaldate_24features.csv')
df_norm = pd.read_csv(r'D:\PROIECT LICENTA\csvfinaldate_24features_normalizat_sigmoid.csv')

# Caracteristica aleasă
feature = 'no_story_2'

# Creează figura cu 2 subgrafice (1 rând, 2 coloane)
fig, axs = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle(f'Distribuția caracteristicii numărului de etaje înainte și după normalizare', fontsize=14)

# Histograma datelor brute
axs[0].hist(df_raw[feature], bins=20, color='skyblue', edgecolor='black')
axs[0].set_title('Date brute')
axs[0].set_xlabel(feature)
axs[0].set_ylabel('Frecvență')

# Histograma datelor normalizate
axs[1].hist(df_norm[feature], bins=20, color='limegreen', edgecolor='black')
axs[1].set_title('Date normalizate (sigmoid)')
axs[1].set_xlabel(feature)
axs[1].set_ylabel('Frecvență')

# Aranjare și salvare
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.savefig('comparatie_no_story_2.png', dpi=300)
plt.show()
