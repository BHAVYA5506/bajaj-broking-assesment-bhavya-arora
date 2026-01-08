from storage.inmemory_db import InMemoryDB

def get_instruments():
    return InMemoryDB.instruments.values()
