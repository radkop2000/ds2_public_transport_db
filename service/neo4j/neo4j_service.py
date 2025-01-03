from service.service import Service
from neo4j import GraphDatabase

class Neo4jService(Service):

    def __init__(self):
        super().__init__()

    def open_connection(self) -> None:
        uri = "bolt://localhost:7687"

        self.driver = GraphDatabase.driver(uri, auth=("neo4j", "password"))
        self.session = self.driver.session()

    def close_connection(self) -> None:
        self.driver.close()

    def clear_database(self) -> None:
        # Delete all nodes and relationships in the database
        query = """
        MATCH (n)
        DETACH DELETE n
        """
        self.session.run(query)

    def init_data(self) -> None:
        # Create Stops
        stops = [
            (1, "Central Station", "Downtown"),
            (2, "City Square", "Midtown"),
            (3, "Old Town", "Downtown"),
            (4, "Green Park", "Suburbs"),
            (5, "Main Avenue", "Midtown"),
        ]
        for stop_id, name, location in stops:
            self.create_stop(stop_id, name, location)

        # Create Routes
        routes = [
            ("R001", "Downtown-Midtown Route", 30, 1),
            ("R002", "Suburbs-Eastside Route", 45, 2),
        ]
        for route_id, name, duration, bus_number in routes:
            self.create_route(route_id, name, duration, bus_number)

        # Associate Stops with Routes
        route_associations = [
            (1, "R001", 1), (2, "R001", 2), (3, "R001", 3),
        ]
        for stop_id, route_id, sequence in route_associations:
            self.associate_stop_with_route(stop_id, route_id, sequence)

        # Create Stop Connections
        connections = [
            (1, 2, 2), (2, 3, 3), (3, 4, 1)
        ]
        for stop1_id, stop2_id, distance in connections:
            self.create_stop_connection(stop1_id, stop2_id, distance)

    def create_stop(self, stop_id, name, location) -> None:
        query = """
        CREATE (stop:Stop {id: $stop_id, name: $name, location: $location})
        RETURN stop
        """
        self.session.run(query, stop_id=stop_id, name=name, location=location)

    def create_route(self, route_id, name, duration, bus_number) -> None:
        query = """
        CREATE (route:BusRoute {id: $route_id, name: $name, duration: $duration, bus_number: $bus_number})
        RETURN route
        """
        self.session.run(query, route_id=route_id, name=name, duration=duration, bus_number=bus_number)

    def associate_stop_with_route(self, stop_id, route_id, sequence) -> None:
        query = """
        MATCH (stop:Stop {id: $stop_id}), (route:BusRoute {id: $route_id})
        CREATE (stop)-[:PART_OF_ROUTE {sequence: $sequence}]->(route)
        """
        self.session.run(query, stop_id=stop_id, route_id=route_id, sequence=sequence)

    def create_stop_connection(self, stop1_id, stop2_id, distance) -> None:
        query = """
        MATCH (stop1:Stop {id: $stop1_id}), (stop2:Stop {id: $stop2_id})
        CREATE (stop1)-[:CONNECTED_TO {distance: $distance}]->(stop2)
        """
        self.session.run(query, stop1_id=stop1_id, stop2_id=stop2_id, distance=distance)

    def find_route_between_stops(self, start_stop_id, end_stop_id) -> dict:
        query = """
        MATCH (start:Stop {id: $start_stop_id}),
              (end:Stop {id: $end_stop_id}),
              path = shortestPath((start)-[:CONNECTED_TO*]-(end))
        WITH path, REDUCE(s = 0, r IN relationships(path) | s + r.distance) AS total_distance
        RETURN path, total_distance
        """
        result = self.session.run(query, start_stop_id=start_stop_id, end_stop_id=end_stop_id)

        route_data = []
        total_distance = 0

        for record in result:
            # Extract the path and total distance from the result
            path = record["path"]
            total_distance = record["total_distance"]

            # Process the stops in the path
            stops_in_order = []
            for node in path.nodes:
                stops_in_order.append({
                    "id": node["id"],
                    "name": node["name"],
                    "location": node["location"]
                })

            # Add path and total distance to the result
            route_data = {
                "stops_in_order": stops_in_order,
                "total_distance": total_distance
            }

        return route_data


    def get_all_stops(self) -> list:
        query = """
        MATCH (stop:Stop)
        RETURN stop.id AS id, stop.name AS name, stop.location AS location
        """
        result = self.session.run(query)
        return [{"id": record["id"], "name": record["name"], "location": record["location"]} for record in result]

    def get_all_routes(self) -> list:
        query = """
        MATCH (route:BusRoute)
        RETURN route.id AS id, route.name AS name, route.duration AS duration, route.bus_number AS bus_number
        """
        result = self.session.run(query)
        return [{"id": record["id"], "name": record["name"], "duration": record["duration"], "bus_number": record["bus_number"]} for record in result]

    def get_route_schedule(self, route_id) -> list:
        query = """
        MATCH (stop:Stop)-[part_of:PART_OF_ROUTE]->(route:BusRoute {id: $route_id})
        RETURN stop.id AS stop_id, stop.name AS stop_name, part_of.sequence AS sequence
        ORDER BY part_of.sequence
        """
        result = self.session.run(query, route_id=route_id)
        return [{"stop_id": record["stop_id"], "stop_name": record["stop_name"], "sequence": record["sequence"]} for
                record in result]
