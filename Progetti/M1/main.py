
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def top_n_prodotti(df, n):
    return df.groupby("Prodotto")["Incasso"].sum().nlargest(n)

df = pd.read_csv("vendite.csv")

#Stampo le informazioni principali
print(df.head(), "\n")
print(df.shape, "\n")
print(df.info(), "\n")

#Aggiungo una colonna al dataset
df["Incasso"] = df["Quantità"] * df["Prezzo_unitario"]


#calcoli con Pandas
print("Incasso totale: ", df["Incasso"].sum())
print("Incasso medio: ", df["Incasso"].mean())
print("I tre prodotti più venduti: ", df.groupby("Prodotto")["Quantità"].sum().nlargest(3))
print("Incasso medio: ", df.groupby(["Negozio", "Prodotto"])["Incasso"].mean())


#Estrazioni con Numpy
quantita = df["Quantità"].to_numpy()
print("Minimo: ", np.min(quantita))
print("Massimo: ", np.max(quantita))
print("Media: ", np.mean(quantita))
print("Deviazione standard: ", np.std(quantita))

#Prezzo unitario con numpy
arr = df[["Quantità", "Prezzo_unitario"]].to_numpy()

errori = 0
for i, e in enumerate(arr):
    incasso = e[0] * e[1]
    if incasso != df["Incasso"][i]:
        errori = errori + 1
print(errori)

#Visualizzare grafico a barre incasso per ogni negozio
df.groupby("Negozio")["Incasso"].sum().plot(kind="bar")
plt.show()

#Percentuale di incassi per ciascun prodotto
df.groupby("Prodotto")["Incasso"].sum().plot(kind= "pie")
plt.show()

#Incassi giornalieri di una catena (Roma)
vendite_roma = df.query("Negozio == 'Roma'")[["Data", "Incasso"]]
plt.plot(vendite_roma["Data"], vendite_roma["Incasso"], marker="o")
plt.title("Andamento incassi - Roma")
plt.xlabel("Data")
plt.ylabel("Incasso (€)")
plt.xticks(rotation=45)  
plt.show()

#Aggiungere una colonna per le categorie
categorie = {
    "Smartphone": "Informatica",
    "Laptop": "Informatica",
    "Tablet": "Informatica",
    "TV": "Elettrodomestici",
    "Cuffie": "Accessori",
    "Smartwatch": "Accessori",
}

df["Categoria"] = df["Prodotto"].map(categorie)
quantita_media = df.groupby("Categoria")["Quantità"].mean()
quantita_media.to_csv("vendite_analizzate.csv")