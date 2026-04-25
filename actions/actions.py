from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

class ActionRestaurantRecommendation(Action):

    def name(self) -> str:
        return "action_restaurant_recommendation"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: dict) -> list:

        restaurants = [
            "Le Gourmet - Centre-ville, cuisine française",
            "Chez Karim - Médina, cuisine marocaine",
            "La Bella Italia - Quartier moderne, pizzas",
        ]

        message = "Voici mes recommandations :\n\n"
        for r in restaurants:
            message += f"- {r}\n"

        dispatcher.utter_message(text=message)
        return []