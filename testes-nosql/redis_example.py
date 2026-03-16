import redis

# Criar client
client = redis.Redis(host='localhost', port=6379, db=0)

# Inserção de String e Hash
client.set('usuario:100', 'João Guilherme')
client.hset('perfil:100', mapping={'idade': 30, 'cidade': 'SP'})

# Consulta
nome = client.get('usuario:100')
print(nome)
perfil = client.hgetall('perfil:100')
print(perfil)

# Atualização (sobrescrever ou incrementar)
client.set('usuario:100', 'João G. Atualizado')
client.hincrby('perfil:100', 'idade', 1) # Aumenta a idade em 1

# Remoção manual
client.delete('usuario:100')
# Definição de tempo de vida (TTL)
client.set('sessao:abc', 'Dados da minha sessão')
client.expire('sessao:abc', 3600) # Expira em 1 hora
