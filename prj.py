import os

# ---------------- Participant Class ----------------
class Participant:
    def __init__(self, PID, name):
        self.PID = PID
        self.name = name


# ---------------- Event Class ----------------
class Event:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity
        self.file = "file.txt"

        # Correct file creation
        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                pass

    # Get participants
    def get_participants(self):
        data = []
        with open(self.file, "r") as f:
            lines = f.readlines()
            for line in lines:
                if line.strip():
                    data.append(line.strip().split(","))
        return data

    # Generate unique ID
    def unique_ID(self):
        participants = self.get_participants()
        if not participants:
            return 1
        return int(participants[-1][0]) + 1

    # Register participant
    def register(self):
        participants = self.get_participants()

        if len(participants) >= self.capacity:
            print("❌ Event full")
            return

        name = input("Enter the name: ")
        PID = self.unique_ID()

        with open(self.file, "a") as f:
            f.write(f"{PID},{name}\n")

        print(f"✅ Data Saved Successfully! ID: {PID}")

    # View participants
    def view(self):
        participants = self.get_participants()

        if not participants:
            print("No participant details found")
            return

        print("\n--- Participant List ---")
        for p in participants:
            print(f"ID: {p[0]} | Name: {p[1]}")


# ---------------- MAIN ----------------
e = Event("Tech Event", 5)

while True:
    print("\n1. Register")
    print("2. View Participants")
    print("3. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        e.register()
    elif ch == 2:
        e.view()
    elif ch == 3:
        print("Exiting...")
        break
    else:
        print("Invalid choice")