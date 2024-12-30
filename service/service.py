from abc import abstractmethod, ABC


class Service(ABC):

    def __init__(self):
        print(f'Service {self.__class__.__name__} started to initialize.')
        self.open_connection()
        self.clear_database()
        self.init_data()
        print(f'Service {self.__class__.__name__} initialized successfully.\n')

    @abstractmethod
    def open_connection(self) -> None:
        pass

    @abstractmethod
    def close_connection(self) -> None:
        pass

    @abstractmethod
    def clear_database(self) -> None:
        pass

    @abstractmethod
    def init_data(self) -> None:
        pass

    def __del__(self):
        self.clear_database()
        self.close_connection()
