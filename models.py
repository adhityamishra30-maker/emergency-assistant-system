from data import helplines, services, colors, tips, levels


class Emergency:
    def __init__(self, name):
        self.name = name
        self.number = helplines[name]
        self.service = services[name]
        self.color = colors[name]
        self._tips = tips[name]

    def get_tips(self):
        return self._tips

    def title(self):
        return self.name + " Emergency"

    def warning(self):
        return "Stay calm and call " + self.number + " now."


class MedicalEmergency(Emergency):
    def __init__(self):
        super().__init__("Medical")

    def warning(self):
        return "Do not give food or water to an unconscious person."


class FireEmergency(Emergency):
    def __init__(self):
        super().__init__("Fire")

    def warning(self):
        return "Never use water on an electrical or oil fire."


class AccidentEmergency(Emergency):
    def __init__(self):
        super().__init__("Accident")

    def warning(self):
        return "Do not remove the helmet of an injured rider."


class TheftEmergency(Emergency):
    def __init__(self):
        super().__init__("Theft")

    def warning(self):
        return "Do not chase or fight the thief."


class OtherEmergency(Emergency):
    def __init__(self):
        super().__init__("Other")


class Report:
    def __init__(self, date, time, etype, priority, name, location, description):
        self.date = date
        self.time = time
        self.etype = etype
        self._priority = "LOW"
        self.set_priority(priority)
        self.name = name
        self.location = location
        self.description = description

    def get_priority(self):
        return self._priority

    def set_priority(self, level):
        if level in levels:
            self._priority = level
        else:
            self._priority = "LOW"

    def to_row(self):
        return [self.date, self.time, self.etype, self._priority, self.name, self.location, self.description]

    def details(self):
        text = "Date: " + self.date + "\n"
        text += "Time: " + self.time + "\n"
        text += "Type: " + self.etype + "\n"
        text += "Priority: " + self._priority + "\n"
        text += "Name: " + self.name + "\n"
        text += "Location: " + self.location + "\n"
        text += "Description: " + self.description
        return text


all_emergencies = {
    1: MedicalEmergency(),
    2: FireEmergency(),
    3: AccidentEmergency(),
    4: TheftEmergency(),
    5: OtherEmergency(),
}
