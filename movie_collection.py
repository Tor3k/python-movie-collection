import sqlite3


connection = sqlite3.connect("movies.db")

cursor = connection.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    genre TEXT NOT NULL,
    year INTEGER,
    rating INTEGER,
    watched INTEGER
)
""")


connection.commit()


def add_movie():

    title = input("Título: ")
    genre = input("Género: ")
    year = int(input("Año: "))
    rating = int(input("Puntuación (1-10): "))

    cursor.execute(
        """
        INSERT INTO movies (title, genre, year, rating, watched)
        VALUES (?, ?, ?, ?, ?)
        """,
        (title, genre, year, rating, 0)
    )

    connection.commit()

    print("Película agregada.")


def show_movies():

    cursor.execute(
        "SELECT * FROM movies"
    )

    movies = cursor.fetchall()

    if not movies:
        print("No hay películas.")
        return

    for movie in movies:

        status = "Vista" if movie[5] else "Pendiente"

        print("-" * 30)
        print(f"ID: {movie[0]}")
        print(f"Título: {movie[1]}")
        print(f"Género: {movie[2]}")
        print(f"Año: {movie[3]}")
        print(f"Puntuación: {movie[4]}")
        print(f"Estado: {status}")


def search_movie():

    title = input("Buscar película: ")

    cursor.execute(
        """
        SELECT * FROM movies
        WHERE title LIKE ?
        """,
        (f"%{title}%",)
    )

    movies = cursor.fetchall()

    for movie in movies:

        print("-" * 30)
        print(f"{movie[1]} ({movie[3]})")


def update_rating():

    movie_id = int(input("ID de película: "))
    rating = int(input("Nueva puntuación: "))

    cursor.execute(
        """
        UPDATE movies
        SET rating = ?
        WHERE id = ?
        """,
        (rating, movie_id)
    )

    connection.commit()

    print("Puntuación actualizada.")


def mark_watched():

    movie_id = int(input("ID de película: "))

    cursor.execute(
        """
        UPDATE movies
        SET watched = 1
        WHERE id = ?
        """,
        (movie_id,)
    )

    connection.commit()

    print("Película marcada como vista.")


def show_pending_movies():

    cursor.execute(
        """
        SELECT * FROM movies
        WHERE watched = 0
        """
    )

    movies = cursor.fetchall()

    for movie in movies:
        print(f"{movie[0]} - {movie[1]}")


def delete_movie():

    movie_id = int(input("ID de película: "))

    cursor.execute(
        """
        DELETE FROM movies
        WHERE id = ?
        """,
        (movie_id,)
    )

    connection.commit()

    print("Película eliminada.")


while True:

    print("""
======== MOVIE COLLECTION ========

1. Agregar película
2. Mostrar películas
3. Buscar película
4. Cambiar puntuación
5. Marcar como vista
6. Mostrar pendientes
7. Eliminar película
0. Salir
""")

    option = input("Opción: ")

    if option == "1":
        add_movie()

    elif option == "2":
        show_movies()

    elif option == "3":
        search_movie()

    elif option == "4":
        update_rating()

    elif option == "5":
        mark_watched()

    elif option == "6":
        show_pending_movies()

    elif option == "7":
        delete_movie()

    elif option == "0":
        break

    else:
        print("Opción inválida.")


connection.close()