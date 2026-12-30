from flyweight import Tree, TreeTextureFactory

def handle_flyweight_pattern():
    factory = TreeTextureFactory()
    tree_types = [
        ("Oak", "Green", "rough"),
        ("Oak", "Green", "smooth"),
        ("Pine", "Dark Green", "needles"),
        ("Birch", "White", "bark"),
    ]
    trees: list[Tree] = []
    
    for i in range(1000):
        name, color, texture = tree_types[i % len(tree_types)]
        tree_type = factory.get_type(name=name, color=color, texture=texture)
        trees.append(Tree(x=i % 100, y=i // 100, type=tree_type))

    for tree in trees:
        tree.draw()


if __name__ == "__main__":
    handle_flyweight_pattern()