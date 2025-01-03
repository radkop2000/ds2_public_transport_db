from service.service import Service
from pymongo import MongoClient
from datetime import datetime

class MongoDBService(Service):
    ticketid: int = 0

    def __init__(self):
        super().__init__()

    def open_connection(self) -> None:
        self.client = MongoClient(f"mongodb://f24_popelrob:zyN4p46AT7@nosql.felk.cvut.cz:42222/f24_popelrob")
        self.db = self.client["f24_popelrob"]

    def close_connection(self) -> None:
        if self.client:
            self.client.close()

    def clear_database(self) -> None:
        self.db.tickets.drop()

    def init_data(self) -> None:
        self.db.create_collection("tickets")
        tickets = [
            {
                "user_id": 1,
                "ticket_id": self.get_ticket_id(),
                "duration": 60,
                "purchase_time": datetime.now(),
                "activation_time": None,
                "status": "inactive",
            },
            {
                "user_id": 2,
                "ticket_id": self.get_ticket_id(),
                "duration": 120,
                "purchase_time": datetime.now(),
                "activation_time": None,
                "status": "inactive",
            },
        ]
        self.db.tickets.insert_many(tickets)

    def get_ticket_id(self) -> int:
        self.ticketid += 1
        return self.ticketid

    def add_ticket(self, user_id: int, duration: int) -> int:
        ticket = {
            "user_id": user_id,
            "ticket_id": self.get_ticket_id(),
            "duration": duration,
            "purchase_time": datetime.now(),
            "activation_time": None,
            "status": "inactive",
        }
        self.db.tickets.insert_one(ticket)
        return ticket["ticket_id"]

    def activate_ticket(self, ticket_id: int) -> (int,int):
        self.db.tickets.update_one(
            {"ticket_id": ticket_id},
            {"$set": {"activation_time": datetime.now(), "status": "active"}}
        )
        return self.db.tickets.find_one({"ticket_id": ticket_id}, {"_id": 0,"user_id": 1, "duration": 1}).values()

    def get_user_tickets(self, user_id: int) -> list:
        return self.db.tickets.find({"user_id": user_id}, {"_id": 0})
