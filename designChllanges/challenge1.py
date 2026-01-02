
class Topic:
    def __init__(self, title):
        self.title = title

class Unit:
    def __init__(self, name):
        self.name = name
        self.topics = [] 

    def add_topic(self, topic):
        self.topics.append(topic)

class Module:
    def __init__(self, name):
        self.name = name
        self.units = []

    def add_unit(self, unit):
        self.units.append(unit)

class Course:
    def __init__(self, title):
        self.title = title
        self.modules = []

    def add_module(self, module):
        self.modules.append(module)