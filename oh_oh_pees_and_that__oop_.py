class Poop:
    def __init__(self, size, colour):
        self.size = size
        self.colour = colour

    def squishability(self):
        if self.size > 10:
            print(f"i am a very squishy poo, because my size is {self.size}, and the bigger the size, the squishier the ME!!") #not necesseraly true
        else:
            print(f"i am not a very squishy poo, because my size is only {self.size} :(")

    def stinkyness(self):
        if self.colour not in ["brown", "green", "black", "red", "orange"]:
            print(f"im a very smelly poo. im {self.colour}")
        elif self.colour != "brown":
            print(f"i am a bad poo. very very bad poo. naughty poo, even. i am {self.colour}")
        else:
            print(f"i am a normal poo poo i am {self.colour}")


#le instance

boingyboingyboingyboingyboing = Poop(20, "blue")
thingamabobjohnson = Poop(7, "green")
eebyaabyee = Poop(4, "brown")
asdfghjkl = Poop(89, "red")

#object in list so loopy poopy it

alldapoops = [boingyboingyboingyboingyboing, thingamabobjohnson, eebyaabyee, asdfghjkl]

for poops in alldapoops:
    poops.squishability()
    poops.stinkyness()
    print("_" * 16) #add clean divider between each one
