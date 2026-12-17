def localizar(faixas, codigo):
    for faixa in faixas:
        if faixa["codigo"] == codigo:
            return faixa
    return None

def minutos_restantes(faixas):
    tempo = 0
    for faixa in faixas:
        if faixa['tocada'] == False:
            tempo += faixa["minutos"]
    if tempo == 0:
        return 0

    return tempo


def registrar(faixas, texto):
    #verficação da String
    texto = texto.strip().upper()
    if texto == "":
        return ("vazio")

    #Busca da Musica
    musica = localizar(faixas, texto)

    #bateria de verificação
    if musica is None:
        return ("inexistente")

    if musica['tocada']:
        return ("repetida")

    musica['tocada'] = True
    return ("ok")



# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
# as gravações são diferencias pelo o seu identificador unico, vulgo id, que no nosso caso e representado pelo codigo das faixas
# no codigo e representado da seguinte maneira usando um for para percorer a lista de faixas procurando uma com o mesmo codigo
#    for faixa in faixas:
#        if faixa["codigo"] == codigo:
#          return faixa

# 2. Total após o primeiro envio e motivo:
# restaria 7 minutos, pois inicialmente so temos 9 minutos e apos tocar a primeira faixa que tem o id d8 tirasse 2 minutos do total que tinhamos

# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
# a faixa A7 e quem seria marcada
