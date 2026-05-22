rooms = {
    "forest": {
        "description": "A dark forest. Branches crack underfoot.",
        "exits": {"north": "village", "east": "castle", "west": "river"},
    },
    "village": {
        "description": "A quiet village. Smoke rises from chimneys.",
        "exits": {"north": "cave", "south": "forest"}
    },
    "cave": {
        "description": "A damp cave. The air is thick with moisture.",
        "exits": {"south": "village"}
    },
    "castle": {
        "description": "An ancient castle. The walls are crumbling.",
        "exits": {"west": "forest"}
    },
    "river": {
        "description": "A flowing river. The water is clear and cold.",
        "exits": {"east": "forest"}
    },

}

current_room = "forest"

def describe_room(room_name):
    room = rooms[room_name]
    print(room["description"])
    print("Exits: " + ", ".join(room["exits"].keys()))

def move(direction):
    global current_room
    room = rooms[current_room]
    if direction in room["exits"]:
        current_room = room["exits"][direction]
        describe_room(current_room)
    else:
        print("You can't go that way.")
print("Welcome to the RPG Game!")
describe_room(current_room)
while True: 
    try:
        command = input("> ").strip().lower()
        if command == "quit":
            print("Thanks for playing!")
            break
        elif command == "look":
            describe_room(current_room)
        else:
            move(command)
    
    except KeyboardInterrupt:
        print("\nYou have been interrupted. Exiting the game.")
        break
