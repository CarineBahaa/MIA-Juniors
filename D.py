import copy
class AethosArchiver :
    def __init__(self):
        self.status = {
        "Fire" : [ "Spark" ] ,
        "Water" : [ "Splash" ]
        }
        self.chronicle = []

    def savedailysnapshot(self) :
        snapshot = copy.deepcopy(self.status)
        self.chronicle.append(snapshot)

    def learnspell(self , element , spell_name):
        if element in self.status:
            self.status[element].append(spell_name)
        else :
            self.status[element] = [spell_name]
            
    def gethistory(self) :
        return self.chronicle

archiver = AethosArchiver ()
archiver.savedailysnapshot()
archiver.learnspell("Fire" , "Blaze")
archiver.savedailysnapshot()
history = archiver.gethistory()
print("Day 1 Fire Spells", history[0]["Fire"])
print("Day 2 Fire Spells", history[1]["Fire"])