# 🎬 Movie Collection

A simple Python console application to manage a personal movie collection using SQLite.

This project was created as a learning exercise to understand the fundamentals of SQL databases and how Python interacts with SQLite through the `sqlite3` module.

## Features

* Add new movies
* View all movies
* Search movies by title
* Update movie ratings
* Mark movies as watched
* Delete movies
* Persistent data storage with SQLite

## Technologies

* Python 3
* SQLite
* sqlite3

## Learning Objectives

This project focuses on learning:

* Creating and connecting to SQLite databases
* Creating tables with SQL
* CRUD operations (Create, Read, Update, Delete)
* SQL commands:

  * CREATE TABLE
  * INSERT INTO
  * SELECT
  * UPDATE
  * DELETE
  * WHERE
  * LIKE
* Using parameterized queries (`?`)
* Working with `cursor.execute()`
* Using `fetchone()` and `fetchall()`
* Saving changes with `commit()`

## Project Structure

```text
Movie_Collection/
│
├── main.py
├── movies.db
└── README.md
```

## How to Run

1. Clone the repository.
2. Open the project folder.
3. Run:

```bash
python main.py
```

The database (`movies.db`) will be created automatically the first time the program is executed.

## Purpose

This project is part of a Python learning roadmap and serves as an introduction to relational databases before integrating SQLite into larger applications such as Smart Inventory.
