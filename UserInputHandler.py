"""
UserInputHandler: Collects and validates user input for car search parameters.

Handles:
- Car preference prompt (e.g., "I want a muscle car under $50k")
- Location (ZIP code)
- Search radius (miles, max 500)
"""

import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class SearchParameters:
    """Container for validated user search inputs."""
    car_preference: str
    zip_code: str
    search_radius_miles: int


class UserInputHandler:

    # MarketCheck API Free Tier is limited to max range of 100 miles
    MAX_SEARCH_RADIUS = 100

    def collect_search_parameters(self) -> SearchParameters:
        print("\n" + "=" * 60)
        print("🤖 Hi, Welcome to SuperCarBuyer, the Premium Car Buying Experience")
        print("=" * 60)

        car_preference = self._get_car_preference()
        zip_code = self._get_zip_code()
        search_radius = self._get_search_radius()

        print("\n" + "=" * 60)
        logger.info(f"Search Parameters Collected:")
        logger.info(f"  Car Preference: {car_preference}")
        logger.info(f"  Location (ZIP): {zip_code}")
        logger.info(f"  Search Radius: {search_radius} miles")
        print("=" * 60 + "\n")

        return SearchParameters(
            car_preference=car_preference,
            zip_code=zip_code,
            search_radius_miles=search_radius,
        )

    def _get_car_preference(self) -> str:

        while True:
            car_preference = input(
                "\n📝 What type of car are you looking for?\n"
                "   (provide as much detail as possible - if you're not sure, that's okay!\n"
                "    e.g., 'I'm having a baby and need a safe 5 seater SUV under $50k for the family')\n"
                "   > "
            ).strip()

            if not car_preference:
                print("   ❌ Please enter a preference")
                continue

            if len(car_preference) < 5:
                print("   ❌ Tell us a bit more about what you're looking for")
                continue

            return car_preference
    def _get_zip_code(self) -> str:
        """
        Prompt user for ZIP code and validate format.

        Returns:
            str: Valid 5-digit ZIP code
        """
        while True:
            zip_code = input(
                "\n📍 Enter your ZIP code:\n"
                "   > "
            ).strip()

            if not zip_code.isdigit() or len(zip_code) != 5:
                print("   ❌ Please enter a valid 5-digit ZIP code")
                continue

            return zip_code

    def _get_search_radius(self) -> int:
        while True:
            try:
                radius_input = input(
                    f"\n📏 Enter search radius in miles (max {self.MAX_SEARCH_RADIUS}):\n"
                    "   > "
                ).strip()

                radius = int(radius_input)

                if radius <= 0:
                    print("   ❌ Radius must be greater than 0")
                    continue

                if radius > self.MAX_SEARCH_RADIUS:
                    print(
                        f"   ❌ Radius cannot exceed {self.MAX_SEARCH_RADIUS} miles"
                    )
                    continue

                return radius

            except ValueError:
                print("   ❌ Please enter a valid number")
                continue