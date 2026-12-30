# Handle creating objects in one place

from composite import File, Folder

def test_add_files():
    file1 = File(name="File 1", size=40)
    file2 = File(name="File 2", size=50)
    file3 = File(name="File 3", size=60)
    
    folder = Folder("Folder 1")
    folder.add_file(file=file1)
    folder.add_file(file=file2)
    folder.add_file(file=file3)
    
    print(f"Folder size: {folder.get_size()}")
    
def test_remove_files():
    file1 = File(name="File 1", size=40)
    file2 = File(name="File 2", size=50)
    file3 = File(name="File 3", size=60)
    
    folder = Folder("Folder 1")
    folder.add_file(file=file1)
    folder.add_file(file=file2)
    folder.add_file(file=file3)
    
    folder.remove_file(file=file2)
    
    print(f"Folder size: {folder.get_size()}")
    
if __name__ == "__main__":
    test_add_files()
    test_remove_files()
    