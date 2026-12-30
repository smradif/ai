from abc import ABC, abstractmethod

class TrafficLightState(ABC):
    @abstractmethod
    def handle_request(self):
        pass
    
class RedState(TrafficLightState):
    def handle_request(self):
        print("Current state is Red")
        
class YellowState(TrafficLightState):
    def handle_request(self):
        print("Current state is Yellow")
        
class GreenState(TrafficLightState):
    def handle_request(self):
        print("Current state is Green")
        
        
class TrafficLightManager:
    def set_state(self, state: TrafficLightState):
        self.__state = state
        
    def request(self):
        self.__state.handle_request()