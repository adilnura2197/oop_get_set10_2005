class Hospital:
    def __init__(self, name, rooms):
        self.name = name
        self.__rooms = rooms

    @property
    def rooms(self):
        return self.__rooms


    @rooms.setter
    def rooms(self, new_rooms):
        self.__rooms = new_rooms


h1 = Hospital('Shifo', 50)

res = h1.rooms
print(res)

h1.rooms = 70s
print(h1.room)
