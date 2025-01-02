from service.service import Service
from pymongo import MongoClient
from datetime import datetime

class MongoDBService(Service):

    def __init__(self):
        super().__init__()
        self.db = None
        self.client = None

    def open_connection(self) -> None:
        self.client = MongoClient(f"mongodb://f24_popelrob:zyN4p46AT7@nosql.felk.cvut.cz:42222/f24_popelrob")
        self.db = self.client["f24_popelrob"]

    def close_connection(self) -> None:
        if self.client:
            self.client.close()
            self.client = None
            self.db = None

    def clear_database(self) -> None:
        self.db.tickets.drop()

    def init_data(self) -> None:

        self.db.create_collection("tickets")
        tickets = [
            {
                "user_id": 1,
                "ticket_id": 101,
                "purchase_time": datetime.now(),
                "activation_time": None,
                "status": "inactive",
            },
            {
                "user_id": 2,
                "ticket_id": 102,
                "purchase_time": datetime.now(),
                "activation_time": None,
                "status": "inactive",
            },
        ]
        self.db.tickets.insert_many(tickets)

    def add_ticket(self, user_id: int, ticket_id: int) -> None:
        ticket = {
            "user_id": user_id,
            "ticket_id": ticket_id,
            "purchase_time": datetime.now(),
            "activation_time": None,
            "status": "inactive",
        }
        self.db.tickets.insert_one(ticket)

    def activate_ticket(self, ticket_id: int) -> None:
        self.db.tickets.update_one(
            {"ticket_id": ticket_id},
            {"$set": {"activation_time": datetime.now(), "status": "active"}}
        )

    def get_user_tickets(self, user_id: int) -> list:
        return list(self.db.tickets.find({"user_id": user_id}, {"_id": 0}))
