eventos = []

with open("../../samples/auth.log", "r", encoding="utf-8") as f:
    conteudo = f.read()
    divisao_log = conteudo.splitlines()

    for item in divisao_log: 
        filtro_log = item.split()

        if len(filtro_log) < 6:
            continue

        evento = {
            "timestamp": filtro_log[0] + " " + filtro_log[1],
            "level": filtro_log[2],
            "event": filtro_log[3],
            "user": filtro_log[4],
            "ip": filtro_log[5]
        } 

        eventos.append(evento)

for item in eventos:
    for chave, valor in item.items():
        print(f"{chave}: {valor}") 
    print("-" * 20)
