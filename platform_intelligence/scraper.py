"""
Simulated platform scrapers for multi-platform account discovery
Now using realistic profile generation based on research data
"""
import random
from .realistic_generator import generate_realistic_profile
from .variants import generate_username_variants
from .username_analyzer import calculate_username_risk_score


class PlatformScraper:
    """Base class for platform-specific scrapers"""
    
    platform_name = "base"
    discovery_probability = 0.70  # 70% chance of finding account
    
    def __init__(self, base_username):
        self.base_username = base_username
        self.variants = generate_username_variants(base_username)
        self.username_risk_score, self.username_analysis = calculate_username_risk_score(base_username)
    
    def simulate_discovery(self):
        """
        Simulate account discovery with probability adjusted by username risk
        
        Returns:
            tuple: (found, username_variant, profile_data)
        """
        # Adjust discovery probability based on username risk
        # High-risk usernames (bots/fakes) are more likely to be found
        # (because they spam multiple platforms)
        adjusted_probability = self.discovery_probability
        
        if self.username_risk_score > 60:
            # Bots/fakes often exist on multiple platforms
            adjusted_probability = min(0.95, self.discovery_probability * 1.3)
        elif self.username_risk_score < 20:
            # Genuine users might not be on all platforms
            adjusted_probability = max(0.50, self.discovery_probability * 0.85)
        
        # Determine if account exists on this platform
        found = random.random() < adjusted_probability
        
        if not found:
            return False, None, None
        
        # Select which variant was "found"
        # Prefer original username for genuine accounts
        if self.username_risk_score < 30:
            username_variant = self.variants[0]  # Original username
        else:
            username_variant = random.choice(self.variants[:5])  # Use top 5 variants
        
        # Generate realistic profile data using research-based generator
        profile_data = generate_realistic_profile(self.platform_name, username_variant)
        
        return True, username_variant, profile_data
    
    def scrape(self):
        """
        Main scraping method
        
        Returns:
            dict: Scraping result with platform data
        """
        found, username_variant, profile_data = self.simulate_discovery()
        
        result = {
            'platform': self.platform_name,
            'found': found,
            'username_variant': username_variant,
            'profile_data': profile_data,
        }
        
        return result


class InstagramScraper(PlatformScraper):
    """Instagram-specific scraper"""
    platform_name = "instagram"
    discovery_probability = 0.75  # Higher probability for Instagram


class FacebookScraper(PlatformScraper):
    """Facebook-specific scraper"""
    platform_name = "facebook"
    discovery_probability = 0.65  # Moderate probability for Facebook


class TwitterScraper(PlatformScraper):
    """Twitter/X-specific scraper"""
    platform_name = "twitter"
    discovery_probability = 0.80  # High probability for Twitter


def scrape_all_platforms(username):
    """
    Scrape all platforms for a given username
    
    Args:
        username (str): Base username to search for
        
    Returns:
        list: List of platform results
    """
    scrapers = [
        InstagramScraper(username),
        FacebookScraper(username),
        TwitterScraper(username),
    ]
    
    results = []
    for scraper in scrapers:
        result = scraper.scrape()
        results.append(result)
    
    return results

