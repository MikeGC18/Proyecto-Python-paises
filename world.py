def buildCountrylist():
    with open('world-data-2023.csv', 'r', encoding='utf-8') as file:
        dataset = file.read()

    filas = dataset.strip().split('\n')
    encabezado, *registros = filas
    columnas = encabezado.split(',')

    paises = []
    for registro in registros:
        infoPais = []
        campo = ''
        dentro_comillas = False

        for country in registro:
            if country == '"':
                dentro_comillas = not dentro_comillas
            elif country == ',' and not dentro_comillas:
                infoPais.append(campo)
                campo = ''
            else:
                campo += country
        infoPais.append(campo)  

        pais = {}
        for columna, dato in zip(columnas, infoPais):
            pais[columna] = dato

        paises.append(pais)

    return paises


def getCountryData(country):
    paises = buildCountrylist()
    for pais in paises:
        if pais["Country"] == country:  
            return pais
    return None


def getCountryNames():
    paises = buildCountrylist()
    nombrePaises = []

    for pais in paises:
        nombrePaises.append(pais["Country"])

    return nombrePaises


