import pandas as pd
from sklearn.model_selection import train_test_split

# Calea către fișierul CSV standardizat
file_path = 'D:/PROIECT LICENTA/csvfinaldate_24features_normalizat_sigmoid.csv'

# Încărcăm datele din CSV
data = pd.read_csv(file_path)

# Împărțim setul de date în seturi de antrenare și testare (70% antrenare, 30% testare)
train_data, test_data = train_test_split(data, test_size=0.4, random_state=42)

# Salvăm seturile de date în fișiere separate
train_file_path = 'D:/PROIECT LICENTA/csvfinaldate_24features_train60.csv'
test_file_path = 'D:/PROIECT LICENTA/csvfinaldate_24features_test40.csv'

train_data.to_csv(train_file_path, index=False)
test_data.to_csv(test_file_path, index=False)

print(f"Setul de date de antrenare a fost salvat în: {train_file_path}")
print(f"Setul de date de testare a fost salvat în: {test_file_path}")
