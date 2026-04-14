ubicacion=["encrusijada", "cagua", "cagua"]
nombres=["Jhoan", "Jesus", "Abrahan"]
edad=[18, 26, 23]
integrantes={}
for i in range(len(nombres)):
    integrantes["nombres"]= nombres
    integrantes["edad"]= edad
    integrantes["ubicacion"]= ubicacion
for i in range(len(integrantes["nombres"])):
    nom= integrantes["nombres"][i]
    edd=integrantes["edad"][i]
    ubi=integrantes["ubicacion"][i]
    print(f"Nombre {nom} Edad {edd} ubicacion {ubi}")
