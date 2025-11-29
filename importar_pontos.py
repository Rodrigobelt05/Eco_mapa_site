import csv
import firebase_admin
from firebase_admin import credentials, firestore

# Caminho da chave do Firebase (arquivo JSON que você baixou)
cred = credentials.Certificate("eco-mapa-477702-firebase-adminsdk.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

# Abre o CSV e faz a leitura linha por linha
with open("pevs.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            nome = row["nome"]
            endereco = row["endereco"]
            lat = float(row["latitude"])
            lng = float(row["longitude"])
            categoria = "geral"  # categoria padrão (você pode mudar depois)

            # Adiciona no Firestore
            db.collection("points").add({
                "name": nome,
                "address": endereco,
                "lat": lat,
                "lng": lng,
                "category": categoria
            })
            print(f"✅ Inserido: {nome}")
        except Exception as e:
            print(f"❌ Erro ao inserir {row}: {e}")

print("🏁 Importação concluída!")