from abc import ABC, abstractmethod


class FoodType:
    french = 1
    american = 2



# Abstract factory
class Restaurant(ABC):
    @abstractmethod
    def make_food(self):
        pass
    
    @abstractmethod
    def make_drink(self):
        pass


class FrenchRestaurant(Restaurant):
    def make_food(self):
        return "Cordon bleu"
    
    def make_drink(self):
        return "Merlot"
    

class AmericanRestaurant(Restaurant):
    def make_food(self):
        return "Hamburger"
    
    def make_drink(self):
        return "Coca-cola"
    

class RestaurantFactory:
    @staticmethod
    def suggest_restaurant(r_type: FoodType):
        if r_type == FoodType.french:
            return FrenchRestaurant()
        elif r_type == FoodType.american:
            return AmericanRestaurant()
        else:
            return None
        

def dine_at(restaurant: Restaurant):
    food = restaurant.make_food()
    drink = restaurant.make_drink()
    print(f"Food: {food}, Drink: {drink}")


if __name__ == "__main__":
    factory = RestaurantFactory()
    
    french_restaurant = factory.suggest_restaurant(FoodType.french)
    american_restaurant = factory.suggest_restaurant(FoodType.american)
    
    dine_at(french_restaurant)
    dine_at(american_restaurant)