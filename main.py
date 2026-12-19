# Wörterbuch erstellen
meme_dict = {
    "КРИНЖ": "Что-то очень странное или стыдное",
    "ЛОЛ": "Что-то очень смешное"
}

# Schleife wird 5-mal wiederholt
for i in range(5):
    # Benutzer gibt ein Wort ein
    word = input("Введите непонятное слово: ").upper()

    # Prüfen, ob das Wort im Wörterbuch steht
    if word in meme_dict:
        # Bedeutung ausgeben
        print(meme_dict[word])

    else:
        # Wenn das Wort nicht gefunden wurde:
        # Nach der Bedeutung fragen
        value = input("Введите значение слова")

        # Neues Wort mit Bedeutung speichern
        meme_dict[word] = value

# Gesamtes Wörterbuch ausgeben
print(meme_dict)
