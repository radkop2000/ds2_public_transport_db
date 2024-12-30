import traceback

import psycopg2
from psycopg2._psycopg import connection, cursor

from service.service import Service


class PostgreSQLService(Service):

    def __init__(self):
        super().__init__()

    def open_connection(self) -> None:
        self.connection = psycopg2.connect(host="nosql.felk.cvut.cz",
                                           database="",
                                           user="f24_popelrob",
                                           password="zyN4p46AT7")
        self.cursor = self.connection.cursor()

    def init_data(self) -> None:
        self.insert_data("service/postgresql/user_data.csv", self.insert_user)
        self.insert_data("service/postgresql/buses_data.csv", self.insert_bus)

        self.connection.commit()

    def insert_data(self, filename: str, insert_function) -> None:
        with open(filename) as f:
            text = f.read()
            for line in text.splitlines()[1:]:
                items = line.split(",")
                insert_function(items)

    def close_connection(self) -> None:
        self.clear_database()
        self.cursor.close()
        self.connection.close()

    def clear_database(self) -> None:
        self.delete_all_buses()
        self.delete_all_users()

    def insert_bus(self, items) -> int:
        insert_buses_query = """
        INSERT INTO buses_data (bus_number, vin, type, build_year, wheelchair_accessible)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING id;
        """
        self.cursor.execute(insert_buses_query, items)
        result = self.cursor.fetchone()
        return result

    def insert_user(self, items) -> int:
        insert_user_query = """
        INSERT INTO user_data (email, password, name, surname)
        VALUES (%s, %s, %s, %s)
        RETURNING id;
        """
        try:
            self.cursor.execute(insert_user_query, items)
            result = self.cursor.fetchone()
            return result
        except Exception as e:
            return -1

    def delete_all_buses(self) -> None:
        delete_buses_query = "DELETE FROM buses_data;"
        self.cursor.execute(delete_buses_query)

    def delete_all_users(self) -> None:
        delete_user_query = "DELETE FROM user_data;"
        self.cursor.execute(delete_user_query)

    def create_user(self, email, password, name, surname) -> int:
        return self.insert_user([email, password, name, surname])
