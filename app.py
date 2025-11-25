from flask import Flask, render_template, request
from world import buildCountrylist, getCountryData, getCountryNames

app = Flask(__name__)

def netejar_valor(valor):
    if type(valor) != str:
        return valor
    return valor.replace("$", "").replace(",", "").replace("%", "").replace('"', "").strip()

@app.route("/", methods=["GET", "POST"])
def index():
    countries = getCountryNames()
    dades = None

    if request.method == "POST":
        country = request.form["country"]
        dades = getCountryData(country)

    return render_template("index.html", countries=countries, dades=dades)

@app.route("/countryData", methods=["GET", "POST"])
def countryData():
    opciones = ["GDP", "Population", "Life expectancy", "Land Area(Km2)"]
    resultados = []
    error = None

    if request.method == "POST":
        variable = request.form["variable"]
        min_val = float(request.form["minimo"])
        max_val = float(request.form["maximo"])

        if min_val > max_val:
            error = "El mínimo no pot ser major que el maxim"
        else:
            paises = buildCountrylist()
            for pais in paises:
                valor = pais.get(variable)

                if valor:
                    valor_limpio = netejar_valor(valor)
                    numero = float(valor_limpio)

                    if min_val <= numero <= max_val:
                        resultados.append(pais["Country"])

            if len(resultados) == 0:
                error = "No se encontraron países con ese filtro"

    return render_template("countryData.html", opciones=opciones, resultados=resultados, error=error)

app.run(debug=True)









