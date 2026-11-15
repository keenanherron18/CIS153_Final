class Prospect:
    def __init__(self, name, position, school, forty_time, score):
        self.name = name
        self.position = position
        self.school = school
        self.forty_time = forty_time
        self.score = score

    def __str__(self):
        return f"{self.name} ({self.position}, {self.school}) - {self.score}"