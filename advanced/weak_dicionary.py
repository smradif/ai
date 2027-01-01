from weakref import WeakKeyDictionary

class Widget:
    def __init__(self, name: str):
        self.name = name

    def __repr__(self):
        return f"Widget ({self.name})"


widget_dict: WeakKeyDictionary[Widget, dict[str, str]] = WeakKeyDictionary()

widget1 = Widget("Button1")
widget2 = Widget("Button2")

widget_dict[widget1] = {"color": "red", "size": "small"}
widget_dict[widget2] = {"color": "green", "size": "medium"}

print(f"Widgets: {[key for key in widget_dict.keys()]}")

del widget1

print(f"Widgets after: {[key for key in widget_dict.keys()]}")