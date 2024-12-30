from cassandra.cluster import Cluster, Session

from service.service import Service


class CassandraService(Service):
    session: Session
    cluster: Cluster

    def __init__(self):
        super().__init__()

    def open_connection(self) -> None:
        self.cluster = Cluster(['127.0.0.1'])
        self.session = self.cluster.connect("")
        self.session.execute("""
                     CREATE KEYSPACE IF NOT EXISTS pucekrad
                     WITH replication = { 'class': 'SimpleStrategy', 'replication_factor': '1' }
                     """)

        self.session.set_keyspace('pucekrad')

    def close_connection(self) -> None:
        self.cluster.shutdown()

    def clear_database(self) -> None:
        self.session.execute("DROP TABLE IF EXISTS bus_logs")
        self.session.execute("DROP TABLE IF EXISTS user_logs")

    def init_data(self) -> None:
        queries = open("service/cassandra/data.cql", 'r').read().split(';')
        list(map(self.session.execute, filter(bool, map(str.strip, queries))))
