import atexit
import time

from service.cassandra.cassandra_service import CassandraService
from service.mongodb.mongodb_service import MongoDBService
from service.neo4j.neo4j_service import Neo4jService
from service.postgresql.postgresql_service import PostgreSQLService
from service.redis.redis_service import RedisService


class ServiceManager:
    def __init__(self):
        start = time.time()
        self.services = {"postgresql": PostgreSQLService(),
                         "redis": RedisService(),
                         "cassandra": CassandraService(),
                         "mongodb": MongoDBService(),
                         "neo4j": Neo4jService()
                         }
        print(f"Initialization took {round(time.time() - start, 2)}s\n")
        atexit.register(self.cleanup)

    def cleanup(self):
        for service_name in list(self.services.keys()):
            del self.services[service_name]

    def get(self, name):
        return self.services[name]
