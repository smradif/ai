from momento import TextEditor, EditorHistory

def handle_text_editor():
    editor = TextEditor()
    history = EditorHistory()
    
    editor.type_word('Hello')
    history.backup(editor=editor)
    editor.type_word("World!")
    print(f"Editor content: {editor.get_content()}")
    
    history.undo(editor=editor)
    print(f"Editor content after undo: {editor.get_content()}")
    
    
if __name__ == "__main__":
    handle_text_editor()