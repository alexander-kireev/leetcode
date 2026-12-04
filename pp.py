class DatabaseSimulator:
    def __init__(self):
        self.values = dict()
        self.nest = []

    def begin(self):
        self.nest.append(dict())

    def get(self, key):
        return self.values.get(key, None)

    def set(self, key, value):
        if not self.nest:
            raise(Exception("No active transaction"))
        
        last = self.nest[-1]
        last[key] = value

    def count(self):
        return len(self.values)

    def commit(self):
        if not self.nest:
            raise(Exception("No active transaction"))

        while self.nest:
            nest = self.nest.pop()

            for key in nest:
                self.values[key] = nest[key]
        

    def rollback(self):
        if not self.nest:
            raise(Exception("No active transaction"))

        self.nest.pop()



db = DatabaseSimulator()
db.begin() # begins a transaction
db.get("a") # returns None
db.set("a", "Hello A")
db.get("a") # returns 'Hello A'
db.set("b", "Hello B")
db.count() # returns 0
db.commit()
db.get("a") # returns 'Hello A'
db.get("b") # returns 'Hello B'
db.count() # returns 2
