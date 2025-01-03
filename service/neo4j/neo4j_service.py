from service.service import Service
from neo4j import GraphDatabase

class Neo4jService(Service):

    def __init__(self):
        super().__init__()

    def open_connection(self) -> None:
        uri = "bolt://localhost:7687"
        user = "f24_popelrob"
        password = "zyN4p46AT7"

        self.driver = GraphDatabase.driver(uri, auth=(user, password))
        self.session = self.driver.session()

    def close_connection(self) -> None:
        self.driver.close()

    def clear_database(self) -> None:
        # Delete all nodes and relationships in the database
        # query = """
        # MATCH (n)
        # DETACH DELETE n
        # """
        # self.session.run(query)
        pass

    def init_data(self) -> None:
        pass