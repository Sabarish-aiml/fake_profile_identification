"""
Platform-specific data generators for simulated profile metadata
"""
import random
from datetime import datetime, timedelta

class BaseGenerator:
    """Base class for platform data generation"""
    
    def __init__(self, username):
        self.username = username
        random.seed(hash(username))  # Consistent data for same username
    
    def generate_account_age_days(self):
        """Generate account age in days"""
        raise NotImplementedError
    
    def generate_post_count(self):
        """Generate number of posts"""
        raise NotImplementedError
    
    def generate_followers(self):
        """Generate follower count"""
        raise NotImplementedError
    
    def generate_following(self):
        """Generate following count"""
        raise NotImplementedError
    
    def generate_bio(self):
        """Generate bio text"""
        raise NotImplementedError
    
    def generate_engagement_rate(self):
        """Generate engagement rate percentage"""
        raise NotImplementedError
    
    def generate_activity_pattern(self):
        """Generate activity time series (7 days)"""
        return [random.randint(0, 20) for _ in range(7)]
    
    def generate_profile_data(self):
        """Generate complete profile data"""
        return {
            'account_age_days': self.generate_account_age_days(),
            'post_count': self.generate_post_count(),
            'followers': self.generate_followers(),
            'following': self.generate_following(),
            'bio_text': self.generate_bio(),
            'engagement_rate': self.generate_engagement_rate(),
            'activity_pattern': self.generate_activity_pattern(),
            'profile_image_hash': f"hash_{hash(self.username) % 100000}",
            'network_cluster_id': random.randint(1, 50)
        }


class InstagramGenerator(BaseGenerator):
    """Instagram-specific data generator - High post frequency, image-heavy"""
    
    def generate_account_age_days(self):
        # Instagram accounts tend to be newer (1-5 years)
        return random.randint(365, 1825)
    
    def generate_post_count(self):
        # High post frequency for Instagram
        return random.randint(50, 2000)
    
    def generate_followers(self):
        # Wide range, potential for influencer anomalies
        base = random.randint(100, 5000)
        if random.random() > 0.85:  # 15% chance of influencer-like count
            base *= random.randint(10, 100)
        return base
    
    def generate_following(self):
        # Usually lower than followers for established accounts
        return random.randint(50, 1500)
    
    def generate_bio(self):
        bios = [
            "📸 Photography enthusiast | Travel lover ✈️",
            "Fitness & lifestyle 💪 | DM for collabs",
            "Just living my best life 🌟",
            "Content creator | Brand partnerships 📧",
            "Foodie 🍕 | Adventure seeker 🏔️"
        ]
        return random.choice(bios)
    
    def generate_engagement_rate(self):
        # Instagram typically has 1-5% engagement
        return round(random.uniform(0.5, 8.0), 2)
    
    def generate_activity_pattern(self):
        # High activity, image-focused
        return [random.randint(5, 30) for _ in range(7)]


class FacebookGenerator(BaseGenerator):
    """Facebook-specific data generator - Older accounts, lower post frequency"""
    
    def generate_account_age_days(self):
        # Facebook accounts tend to be older (3-15 years)
        return random.randint(1095, 5475)
    
    def generate_post_count(self):
        # Lower post frequency
        return random.randint(20, 800)
    
    def generate_followers(self):
        # Facebook uses "friends" - typically 200-2000
        return random.randint(150, 2500)
    
    def generate_following(self):
        # Similar to followers (mutual friends)
        followers = self.generate_followers()
        return int(followers * random.uniform(0.7, 1.3))
    
    def generate_bio(self):
        bios = [
            "Living life to the fullest",
            "Proud parent | Dog lover",
            "Work hard, play harder",
            "Family first ❤️",
            "Entrepreneur | Motivational speaker"
        ]
        return random.choice(bios)
    
    def generate_engagement_rate(self):
        # Facebook has lower engagement rates
        return round(random.uniform(0.2, 3.0), 2)
    
    def generate_activity_pattern(self):
        # Moderate activity
        return [random.randint(1, 15) for _ in range(7)]


class TwitterGenerator(BaseGenerator):
    """Twitter/X-specific data generator - High text activity, bot-like patterns"""
    
    def generate_account_age_days(self):
        # Twitter accounts vary widely (1-10 years)
        return random.randint(365, 3650)
    
    def generate_post_count(self):
        # Very high tweet counts possible
        base = random.randint(100, 5000)
        if random.random() > 0.7:  # 30% chance of very active user
            base *= random.randint(2, 20)
        return base
    
    def generate_followers(self):
        # Wide range
        return random.randint(50, 10000)
    
    def generate_following(self):
        # Often follows many accounts
        return random.randint(100, 5000)
    
    def generate_bio(self):
        bios = [
            "Tech enthusiast | Developer | Coffee addict ☕",
            "Opinions are my own | RT ≠ endorsement",
            "Writer | Blogger | Podcast host 🎙️",
            "Digital marketing expert | Speaker",
            "News junkie | Political commentary"
        ]
        return random.choice(bios)
    
    def generate_engagement_rate(self):
        # Twitter engagement varies widely
        return round(random.uniform(0.1, 5.0), 2)
    
    def generate_activity_pattern(self):
        # Very high activity, potential bot-like bursts
        pattern = [random.randint(10, 50) for _ in range(7)]
        # Add occasional burst
        if random.random() > 0.6:
            pattern[random.randint(0, 6)] = random.randint(80, 150)
        return pattern


def get_generator_for_platform(platform, username):
    """
    Factory function to get appropriate generator for platform
    
    Args:
        platform (str): Platform name ('instagram', 'facebook', 'twitter')
        username (str): Username to generate data for
        
    Returns:
        BaseGenerator: Platform-specific generator instance
    """
    generators = {
        'instagram': InstagramGenerator,
        'facebook': FacebookGenerator,
        'twitter': TwitterGenerator,
    }
    
    generator_class = generators.get(platform.lower())
    if not generator_class:
        raise ValueError(f"Unknown platform: {platform}")
    
    return generator_class(username)
