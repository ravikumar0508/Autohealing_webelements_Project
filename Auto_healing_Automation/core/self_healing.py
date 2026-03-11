import json
from difflib import SequenceMatcher

class SelfHealing:

    def __init__(self, driver):
        self.driver = driver

    def similarity(self, a, b):
        return SequenceMatcher(None, a, b).ratio()

    def find_best_match(self, elements, locator):

        best_score = 0
        best_element = None

        for element in elements:

            attr = element.get_attribute("id")

            if attr:

                score = self.similarity(locator, attr)

                if score > best_score:
                    best_score = score
                    best_element = element

        return best_element

    def heal_locator(self, locator):

        elements = self.driver.find_elements("xpath", "//*")

        element = self.find_best_match(elements, locator)

        return element