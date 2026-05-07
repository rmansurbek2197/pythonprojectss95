class StoryNode:
    def __init__(self, text, choices=None):
        self.text = text
        self.choices = choices if choices else []

class Story:
    def __init__(self):
        self.current_node = None

    def add_node(self, node):
        if not self.current_node:
            self.current_node = node
        else:
            self.current_node.choices.append((node.text, node))

    def play(self):
        while self.current_node:
            print(self.current_node.text)
            if not self.current_node.choices:
                break
            for i, choice in enumerate(self.current_node.choices):
                print(f"{i+1}. {choice[0]}")
            choice_index = int(input("Choose a option: ")) - 1
            if choice_index < 0 or choice_index >= len(self.current_node.choices):
                print("Invalid choice. Please choose a valid option.")
                continue
            self.current_node = self.current_node.choices[choice_index][1]

story = Story()
node1 = StoryNode("You are in a dark room. There is a door to your north and a door to your south.")
node2 = StoryNode("You are in a bright room. There is a door to your east and a door to your west.")
node3 = StoryNode("You are in a garden. There is a path to your north and a path to your south.")

node1.choices.append(("Go north", node2))
node1.choices.append(("Go south", node3))
node2.choices.append(("Go east", node1))
node2.choices.append(("Go west", node3))
node3.choices.append(("Go north", node1))
node3.choices.append(("Go south", node2))

story.add_node(node1)
story.play()