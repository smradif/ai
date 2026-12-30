from mediator import ChatRoom, ChatUser

def handle_chat_room():
    chat_room = ChatRoom()
    joe = ChatUser(mediator=chat_room, name="Joe")
    bob = ChatUser(mediator=chat_room, name="Bob")
    sam = ChatUser(mediator=chat_room, name="Sam")
    
    chat_room.register_user(joe)
    chat_room.register_user(bob)
    chat_room.register_user(sam)
    
    joe.send("Hello all")
    
    
if __name__ == "__main__":
    handle_chat_room()