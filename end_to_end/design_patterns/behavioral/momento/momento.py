import datetime
from collections import deque


class EditorMomento:
    def __init__(self, content: str, saved_at: datetime.datetime) -> None:
        self.__content = content
        self.__saved_at = saved_at

    def get_content(self):
        return self.__content
    def get_saved_at(self):
        return self.__saved_at
    
    
class TextEditor:
    __content: str = ""

    def type_word(self, word: str):
        self.__content = f"{self.__content} {word}"

    def save(self):
        return EditorMomento(
            content=self.__content,
            saved_at=datetime.datetime.now(datetime.timezone.utc),
        )
    def restore(self, momento: EditorMomento):
        self.__content = momento.get_content()
        
    def get_content(self):
        return self.__content

class EditorHistory:
    __history = deque[EditorMomento]()
    
    def backup(self, editor: TextEditor):
        self.__history.append(editor.save())
        
    def undo(self, editor: TextEditor):
        if self.__history:
            editor.restore(self.__history.pop())