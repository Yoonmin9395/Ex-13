class Restaurant:
    def __init__(self, restaurant_name, cuisine_type, rating):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.rating =rating

    def describe_restaurant(self):
        print(f'Название ресторана: {self.restaurant_name}')
        print(f'Тип кухни: {self.cuisine_type}')
        print(f'Рейтинг: {self.rating}')

    def open_restaurant(self):
        print(f'{self.restaurant_name} открыт!')

newRestaurant = Restaurant("Кимчи", "Корейская", 5)
print(f'Название ресторана {newRestaurant.restaurant_name}')
print(f'Тип кухни {newRestaurant.cuisine_type}')
print(f'Рейтинг: {newRestaurant.rating}')

newRestaurant.describe_restaurant()
newRestaurant.open_restaurant()