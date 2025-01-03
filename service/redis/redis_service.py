from service.service import Service
import redis


class RedisService(Service):

    def __init__(self):
        super().__init__()

    def open_connection(self) -> None:
        # Establish Redis connection
        self.r = redis.Redis(
            host='localhost',
            port=6450,
            db=0,
            password='YXE3hbs845'
        )

    def close_connection(self) -> None:
        if self.r:
            self.r.close()

    def clear_database(self) -> None:
        self.r.flushdb()
        pass

    def init_data(self) -> None:
        self.activate_ticket(1, 101, 60)
        self.activate_ticket(2, 102, 120)
        self.update_bus_location(1, 20.0, 20.0)

    # TODO: cache calls from postgres

    # Function for tracking bus locations: GEOADD
    def update_bus_location(self, bus_id: int, latitude: float, longitude: float) -> None:
        key = f'bus:{bus_id}:location'
        self.r.geoadd('bus_locations', (longitude, latitude, bus_id))

    # Function for retrieving bus location: GEOPOS
    def get_bus_location(self, bus_id: int) -> tuple:
        bus_location = self.r.geopos('bus_locations', bus_id)
        return bus_location[0]

    # Function for retrieving nearby buses: GEOSEARCH
    def get_nearby_buses(self, latitude: float, longitude: float, radius_km: float) -> list:
        nearby_buses = self.r.geosearch(
            name='bus_locations',
            longitude=longitude,
            latitude=latitude,
            radius=radius_km,
            unit='km'
        )
        return [bus.decode('utf-8') for bus in nearby_buses]

    # Function to add a ticket: SET, LPUSH
    def activate_ticket(self, user_id, ticket_id, duration_in_seconds) -> None:
        ticket_key = f"user:{user_id}:ticket:{ticket_id}"
        self.r.set(ticket_key, "active", ex=duration_in_seconds)
        self.r.lpush(f"user:{user_id}:active_tickets", ticket_id)
        print(f"Added ticket {ticket_id} for user {user_id}, expires in {duration_in_seconds} seconds.")

    # Function to get active tickets: LRANGE
    def get_active_tickets(self, user_id) -> list:
        self.cleanup_expired_tickets(user_id)
        active_tickets_key = f"user:{user_id}:active_tickets"
        active_tickets = self.r.lrange(active_tickets_key, 0, -1)
        decoded_tickets = [ticket.decode('utf-8') for ticket in active_tickets]
        print(f"Active tickets for user {user_id}: {decoded_tickets}")
        return decoded_tickets

    # Function to remove expired tickets: LREM
    def cleanup_expired_tickets(self, user_id) -> None:
        active_tickets_key = f"user:{user_id}:active_tickets"
        all_tickets = self.r.lrange(active_tickets_key, 0, -1)
        for ticket in all_tickets:
            ticket_id = ticket.decode('utf-8')  # Decode the ticket ID
            if not self.r.exists(f"user:{user_id}:ticket:{ticket_id}"):
                self.r.lrem(active_tickets_key, 0, ticket)
                print(f"Removed expired ticket {ticket_id} for user {user_id}.")