import pandas as pd
from sklearn.model_selection import train_test_split


file_path = 'D:/PROIECT LICENTA/csvfinaldate_24features_normalizat_sigmoid.csv'


data = pd.read_csv(file_path)


train_data, test_data = train_test_split(data, test_size=0.3, random_state=42)


train_file_path = 'D:/PROIECT LICENTA/csvfinaldate_24features_train70.csv'
test_file_path = 'D:/PROIECT LICENTA/csvfinaldate_24features_test30.csv'

train_data.to_csv(train_file_path, index=False)
test_data.to_csv(test_file_path, index=False)

print(f"Setul de date de antrenare a fost salvat în: {train_file_path}")
print(f"Setul de date de testare a fost salvat în: {test_file_path}")
