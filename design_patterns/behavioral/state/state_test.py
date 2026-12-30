from state import RedState, GreenState, YellowState, TrafficLightManager

def handle_traffic_light():
    manager = TrafficLightManager()
    red = RedState()
    yellow = YellowState()
    green = GreenState()
    
    manager.set_state(red)
    manager.request()
    
    manager.set_state(yellow)
    manager.request()
        
    manager.set_state(green)
    manager.request()
    
if __name__ == "__main__":
    handle_traffic_light()