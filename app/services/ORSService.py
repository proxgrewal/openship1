import openrouteservice
import logging

from app.core.config import settings


class ORSService:
    def __init__(self):

        if not settings.ORS_API_KEY:
            raise Exception('ORS_API_KEY not set')

        self.client = openrouteservice.Client(key=settings.ORS_API_KEY)
        self.logger = logging.getLogger(__name__)

    def geocode_address(self, text: str, country: str = None):
        """
        Converts a text address into [lon, lat] coordinates.
        :param country: ISO 3166-1 alpha-2 or alpha-3 code (e.g., 'US', 'DEU')
        """
        try:
            # Uses the Pelias search engine
            result = self.client.pelias_search(text=text)
            if result and 'features' in result and len(result['features']) > 0:
                # Return the first (most relevant) result
                return result['features'][0]['geometry']['coordinates']
            return None
        except Exception as e:
            self.logger.error(f"Geocoding error: {e}")
            return None

    def get_distance_matrix(self, locations: list, profile: str = 'driving-car', metrics=['distance', 'duration']):
        """
        Returns a matrix of distances and/or durations between all points.
        :param locations: List of [lon, lat] coordinates
        :param metrics: ['distance'], ['duration'], or ['distance', 'duration']
        """
        try:
            # Matrix API returns a square matrix by default
            matrix = self.client.distance_matrix(
                locations=locations,
                profile=profile,
                metrics=metrics,
                units='km' # Returns distances in kilometers
            )
            return matrix
        except Exception as e:
            self.logger.error(f"Matrix calculation error: {e}")
            return None