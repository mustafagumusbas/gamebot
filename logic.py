
import sqlite3

class DB_Manager:
    def __init__(self, db):
        self.db = db

    def select(self, sql, data=()):
        conn = sqlite3.connect(self.db)
        with conn:
            cur = conn.cursor()
            cur.execute(sql, data)
            return cur.fetchall()

    def games_by_dev(self, dev):
        return self.select(
            "SELECT title FROM games WHERE developer=?", (dev,)
        )

    def recommend_by_genre(self, genre):
        return self.select(
            "SELECT title FROM games WHERE genre=? ORDER BY RANDOM() LIMIT 1",
            (genre,)
        )

    def games_by_genre(self, genre):
        return self.select(
            "SELECT title FROM games WHERE genre=?", (genre,)
        )
    def count_by_genre(self, genre):
        return self.select(
            "SELECT COUNT(*) FROM games WHERE genre=?", (genre,)
        )[0][0]


    def games_above_8(self):
        return self.select(
            "SELECT title, rating FROM games WHERE rating > 8"
        )

    def games_by_platform(self, platform):
        return self.select(
            "SELECT title FROM games WHERE platform=?",
            (platform,)
        )

    def games_by_publisher(self, publisher):
        return self.select(
            "SELECT title FROM games WHERE publisher=?",
            (publisher,)
        )

    def random_game(self):
        return self.select(
            "SELECT title FROM games ORDER BY RANDOM() LIMIT 1"
        )

    def top_rated(self, limit=5):
        return self.select(
            "SELECT title, rating FROM games ORDER BY rating DESC LIMIT ?",
            (limit,)
        )

    def worst_rated(self, limit=5):
        return self.select(
            "SELECT title, rating FROM games ORDER BY rating ASC LIMIT ?",
            (limit,)
        )

    def publisher_count(self, publisher):
        return self.select(
            "SELECT COUNT(*) FROM games WHERE publisher=?",
            (publisher,)
        )[0][0]

    def random_by_publisher(self, publisher):
        return self.select(
            "SELECT title FROM games WHERE publisher=? ORDER BY RANDOM() LIMIT 1",
            (publisher,)
        )

    def avg_rating_by_publisher(self, publisher):
        return self.select(
            "SELECT AVG(rating) FROM games WHERE publisher=?",
            (publisher,)
        )[0][0]

    def best_by_genre(self, genre):
        return self.select(
            "SELECT title, rating FROM games WHERE genre=? ORDER BY rating DESC LIMIT 1",
            (genre,)
        )

    def publisher_list(self):
        return self.select(
            "SELECT DISTINCT publisher FROM games"
        )

