from service.service import Service


class MongoDBService(Service):

    def __init__(self):
        super().__init__()

    def open_connection(self) -> None:
        pass

    def close_connection(self) -> None:
        pass

    def clear_database(self) -> None:
        pass

    def init_data(self) -> None:
        pass