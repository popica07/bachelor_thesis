import matplotlib.pyplot as plt

# Definim etichetele și valorile
scenarios = ['80/20 - Train/Test', '70/30 - Train/Test', '60/40 - Train/Test']
train_sizes = [80, 70, 60]  # Procentele de antrenare
test_sizes = [20, 30, 40]   # Procentele de testare

# Definim culorile
colors_train = ['#FF9999', '#66B3FF', '#99FF99']
colors_test = ['#FFCC99', '#FF9966', '#FF6666']

# Creăm figura
fig, ax = plt.subplots(figsize=(10, 6))

# Diagrama de bare pentru train
ax.bar(scenarios, train_sizes, color=colors_train, label="Train (Antrenare)", width=0.4, align='center')

# Diagrama de bare pentru test
ax.bar(scenarios, test_sizes, color=colors_test, label="Test (Testare)", width=0.4, align='edge')

# Adăugăm etichete
ax.set_ylabel('Procentaj')
ax.set_title('Proporția seturilor de date pentru antrenare și testare')
ax.legend()

# Afișăm graficul
plt.show()
