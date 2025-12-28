"""
Region Filter Module
Handles filtering and targeting by geographic regions
"""

import geopy
from geopy.geocoders import Nominatim
from geopy.distance import geodesic
import logging
from typing import Dict, List, Tuple

class RegionFilter:
    """Handles geographic region filtering for scraping"""
    
    def __init__(self):
        self.geolocator = Nominatim(user_agent="web_scraper")
        self.logger = logging.getLogger(__name__)
    
    def get_coordinates(self, location: str) -> Tuple[float, float]:
        """
        Get coordinates for a location string
        
        Args:
            location: Location string (city, address, zip code, etc.)
            
        Returns:
            Tuple of (latitude, longitude) or None
        """
        try:
            location_data = self.geolocator.geocode(location)
            if location_data:
                return (location_data.latitude, location_data.longitude)
        except Exception as e:
            self.logger.error(f"Error geocoding {location}: {str(e)}")
        return None
    
    def create_geo_fence(self, center: Tuple[float, float], radius_miles: float) -> Dict:
        """
        Create a geo-fence around a center point
        
        Args:
            center: Tuple of (latitude, longitude)
            radius_miles: Radius in miles
            
        Returns:
            Dictionary with geo-fence parameters
        """
        return {
            'center': center,
            'radius_miles': radius_miles,
            'radius_km': radius_miles * 1.60934
        }
    
    def is_in_geo_fence(self, point: Tuple[float, float], geo_fence: Dict) -> bool:
        """
        Check if a point is within a geo-fence
        
        Args:
            point: Tuple of (latitude, longitude) to check
            geo_fence: Geo-fence dictionary
            
        Returns:
            True if point is within fence
        """
        center = geo_fence['center']
        radius_km = geo_fence['radius_km']
        
        distance = geodesic(center, point).kilometers
        return distance <= radius_km
    
    def get_region_filter(self, city: str = None, zip_code: str = None, 
                         state: str = None, geo_fence: Dict = None) -> Dict:
        """
        Create a region filter dictionary
        
        Args:
            city: City name
            zip_code: ZIP code
            state: State name or abbreviation
            geo_fence: Geo-fence dictionary
            
        Returns:
            Region filter dictionary
        """
        filter_dict = {}
        
        if city:
            filter_dict['city'] = city
        
        if zip_code:
            filter_dict['zip_code'] = zip_code
        
        if state:
            filter_dict['state'] = state
        
        if geo_fence:
            filter_dict['geo_fence'] = geo_fence
        
        # Build location string for geocoding
        location_parts = []
        if city:
            location_parts.append(city)
        if state:
            location_parts.append(state)
        if zip_code:
            location_parts.append(zip_code)
        
        if location_parts:
            location_str = ', '.join(location_parts)
            coords = self.get_coordinates(location_str)
            if coords:
                filter_dict['coordinates'] = coords
        
        return filter_dict
    
    def get_nearby_zips(self, center: Tuple[float, float], radius_miles: float) -> List[str]:
        """
        Get ZIP codes within a radius (requires external data source)
        
        Args:
            center: Center coordinates
            radius_miles: Radius in miles
            
        Returns:
            List of ZIP codes
        """
        # This would require a ZIP code database
        # For now, return empty list
        self.logger.warning("ZIP code lookup requires external database")
        return []


