# When dealing with the creation of similar objects you can use cached items

class TreeType:
    def __init__(self, name: str, color: str, texture: str) -> None:
        self.__name = name
        self.__color = color
        self.__texture = texture  # Memory heavy

    def draw(self, x: int, y: int):
        print(
            f"Drawing {self.__name} {self.__color} at {x} {y}using texture {self.__texture}"
        )


class TreeTextureFactory:
    def __init__(self) -> None:
        self.__tree_types: dict[str, TreeType] = {}

    def get_type(self, name: str, color: str, texture: str):
        key = f"{name}_{color}_{texture}"
        existing_type = self.__tree_types.get(key)
        if existing_type is not None:
            return existing_type
        tree_type = TreeType(name=name, color=color, texture=texture)
        self.__tree_types[key] = tree_type
        return tree_type


class Tree:
    def __init__(self, x: int, y: int, type: TreeType) -> None:
        self.__x = x
        self.__y = y
        self.__type = type

    def draw(self):
        self.__type.draw(x=self.__x, y=self.__y)
