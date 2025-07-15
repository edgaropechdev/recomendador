from flask import Flask, render_template, request
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

df = pd.read_csv("user_ratings.csv")
matriz = df.pivot_table(index='usuario', columns='pelicula', values='calificacion').fillna(0)
similitud = cosine_similarity(matriz.T)
similitud_df = pd.DataFrame(similitud, index=matriz.columns, columns=matriz.columns)

@app.route("/", methods=["GET", "POST"])
def index():
    recomendadas = None
    pelicula_objetivo = None

    if request.method == "POST":
        pelicula_objetivo = request.form.get("pelicula")
        if pelicula_objetivo in similitud_df.columns:
            recomendaciones = similitud_df[pelicula_objetivo].sort_values(ascending=False)
            recomendadas = recomendaciones[1:].round(2).to_dict()

    peliculas = list(matriz.columns)
    return render_template("index.html",
                           peliculas=peliculas,
                           pelicula_objetivo=pelicula_objetivo,
                           recomendadas=recomendadas)

if __name__ == "__main__":
    app.run(debug=True)
