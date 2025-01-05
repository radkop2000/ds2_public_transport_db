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

    def get_travel_history(self, user_id):
        try:
            query = """
            SELECT log_id, session_id, actions, preferences, error_logs, user_details
            FROM user_logs
            WHERE user_id = %s;
            """

            result = self.session.execute(query, (user_id,))

            travel_history = []
            for row in result:
                travel_history.append({
                    "log_id": row.log_id,
                    "session_id": row.session_id,
                    "actions": row.actions,
                    "preferences": dict(row.preferences),
                    "error_logs": list(row.error_logs) if row.error_logs else [],
                    "user_details": {
                        "name": row.user_details[0],
                        "status": row.user_details[1],
                        "timestamp": row.user_details[2].isoformat()
                    }
                })

            return travel_history
        except Exception as e:
            raise RuntimeError(f"Error fetching travel history for user_id {user_id}: {str(e)}")

    def save_user_activity_log(self, log_id, user_id, session_id, actions, preferences, error_logs, user_details):
        query = """
        INSERT INTO user_logs (log_id, user_id, session_id, actions, preferences, error_logs, user_details)
        VALUES (%s, %s, %s, %s, %s, %s, (%s, %s, %s))
        """
        self.session.execute(query, (
            log_id,
            user_id,
            session_id,
            actions,
            preferences,
            error_logs,
            user_details[0],
            user_details[1],
            user_details[2]
        ))

    def save_bus_activity_log(self, log_id, bus_id, route_id, stops_visited, fare_info, maintenance_schedule,
                              driver_details):
        query = """
        INSERT INTO bus_logs (log_id, bus_id, route_id, stops_visited, fare_info, maintenance_schedule, driver_details)
        VALUES (%s, %s, %s, %s, %s, %s, (%s, %s, %s))
        """
        self.session.execute(query, (
            log_id,
            bus_id,
            route_id,
            stops_visited,
            fare_info,
            maintenance_schedule,
            driver_details[0],
            driver_details[1],
            driver_details[2]
        ))