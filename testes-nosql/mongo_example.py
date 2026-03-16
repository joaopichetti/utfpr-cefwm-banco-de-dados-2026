from pymongo import MongoClient

# Criar client
client = MongoClient('mongodb://rootuser:rootpassword@localhost:27017/')

db = client.loja

# Inserção única e múltipla
db.produtos.insert_one({"nome": "Laptop", "preco": 4500})
db.produtos.insert_many([
    {"nome": "Mouse", "estoque": 50},
    {"nome": "Monitor", "categoria": "Hardware"},
    {"nome": "Teclado", "estoque": 20},
    {"nome": "Impressora", "categoria": "Hardware", "estoque": 5},
    {"nome": "Webcam", "categoria": "Hardware", "estoque": 10}
])

# Buscar um e listar vários
produto = db.produtos.find_one({"nome": "Mouse"})
print(produto)
caros = db.produtos.find({"preco": {"$gt": 1000}})
for p in caros:
    print(p['nome'])

# Atualizar um campo ou incrementar estoque
db.produtos.update_one({"nome": "Laptop"}, {"$set": {"preco": 4300}})
db.produtos.update_many({}, {"$inc": {"estoque": 10}})

# Deletar um ou todos que atendem ao filtro
db.produtos.delete_one({"nome": "Mouse"})
db.produtos.delete_many({"categoria": {"$eq": None}})

# Exemplo: Soma de estoques de produtos por categoria
pipeline = [
    {"$match": {"estoque": {"$gt": 10}}},
    {"$group": {"_id": "$categoria", "total": {"$sum": "$estoque"}}}
]
resultados = db.produtos.aggregate(pipeline)
for r in resultados:
    print(r)
