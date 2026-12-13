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

    def save(self, filename):
        with open(filename, 'w')as f:
            json.dump(self.notes, f, indent=2)
store = NoteStore()
store.add("DSA", "Two Sum uses seen[need]")
store.add("DSA", "Sliding Window tracks left and right")
store.add("Python", "List of dicts works like JSON")
store.save("notes.json")
print(store.search("DSA"))