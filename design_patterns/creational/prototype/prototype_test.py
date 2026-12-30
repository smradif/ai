from prototype import Circle
        
if __name__ == "__main__":
    print("Original circle:")
    circle = Circle(color='red')
    circle.draw()
    
    print("---------------------")
    print("Cloned circle:")
    cloned_circle = circle.clone(color='blue')
    cloned_circle.draw()
