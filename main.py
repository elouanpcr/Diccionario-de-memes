diccionario = {
    "CRINGE": "Algo excepcionalmente raro o embarazoso",
    "LOL": "Una respuesta común a algo gracioso",
    "ROFL": "Una respuesta a una broma",
    "SHEESH": "Ligera desaprobación",
    "CREEPY": "Aterrador, siniestro",
    "AGGRO": "Ponerse agresivo/enojado"

}

print("Hola buenos días")
for i in range(5):
    
    palabra = input("Ingrese la palabra a buscar").upper()
    
    if palabra in diccionario.keys():
        print(diccionario[palabra])
    
    else:
        print("No se encuentra la palabra, perdon")

print("Vuelva pronto")
