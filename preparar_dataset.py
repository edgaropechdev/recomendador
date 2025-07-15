import pandas as pd

RATINGS_CSV = "ml-latest-small/ratings.csv"
MOVIES_CSV = "ml-latest-small/movies.csv"
OUTPUT_CSV = "user_ratings.csv"
TOP_N_PELICULAS = 100

print("📥 Cargando datos…")
ratings = pd.read_csv(RATINGS_CSV)
movies = pd.read_csv(MOVIES_CSV)

conteo = ratings.groupby("movieId").size().reset_index(name="num_calificaciones")
top_movies = conteo.sort_values(by="num_calificaciones", ascending=False).head(TOP_N_PELICULAS)

print(f"🎯 Seleccionadas las {TOP_N_PELICULAS} películas más populares.")

ratings_filtradas = ratings[ratings["movieId"].isin(top_movies["movieId"])]
df = pd.merge(ratings_filtradas, movies, on="movieId")

df = df[["userId", "title", "rating"]]
df.columns = ["usuario", "pelicula", "calificacion"]

df.to_csv(OUTPUT_CSV, index=False)

print(f"✅ Dataset listo y guardado como {OUTPUT_CSV}")
print("📊 Películas incluidas:")
print(df["pelicula"].value_counts().head(10))
