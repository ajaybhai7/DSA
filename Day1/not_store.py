import json
class NoteStore(object):
    def __init__(self):
        self.notes = []
    def add(self, topic, text):
        note = {
            "topic": topic,
            "text": text
        }
        self.notes.append(note)

    def search(self, topic):
        noter = []
        for n in self.notes:
            if n["topic"].lower() == topic.lower():
                noter.append(n)
        return noter