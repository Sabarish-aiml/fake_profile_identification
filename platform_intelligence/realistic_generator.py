"""
Realistic profile generator using statistical distributions based on research data
"""
import random
import numpy as np
from .research_data import (
    INSTAGRAM_STATS, FACEBOOK_STATS, TWITTER_STATS,
    COMMON_FIRST_NAMES, COMMON_LAST_NAMES
)
from .username_analyzer import calculate_username_risk_score


def sample_from_distribution(dist_params):
    """
    Sample from a normal distribution with given parameters
    
    Args:
        dist_params (dict): Dictionary with 'mean' and 'std' keys
        
    Returns:
        float: Sampled value
    """
    mean = dist_params['mean']
    std = dist_params['std']
    min_val = dist_params.get('min', 0)
    max_val = dist_params.get('max', float('inf'))
    
    # Sample from normal distribution
    value = np.random.normal(mean, std)
    
    # Clip to min/max
    value = max(min_val, min(max_val, value))
    
    return int(value) if value > 1 else value


def determine_account_type(username):
    """
    Determine likely account type based on username analysis
    
    Args:
        username (str): Username to analyze
        
    Returns:
        str: 'genuine', 'fake', 'bought_followers', or 'bot'
    """
    risk_score, details = calculate_username_risk_score(username)
    
    # High risk usernames are likely fake/bot
    if risk_score >= 60:
        return 'bot' if 'bot' in details.get('bot_patterns', []) else 'fake'
    elif risk_score >= 40:
        # Moderate risk - could be bought followers scenario
        return 'bought_followers' if random.random() > 0.5 else 'fake'
    else:
        # Low risk - likely genuine
        return 'genuine'


class RealisticInstagramGenerator:
    """Generate realistic Instagram profiles based on username analysis"""
    
    def __init__(self, username):
        self.username = username
        self.account_type = determine_account_type(username)
        self.stats = INSTAGRAM_STATS.get(self.account_type, INSTAGRAM_STATS['genuine'])
    
    def generate_profile(self):
        """Generate complete realistic profile"""
        # Sample from appropriate distribution
        account_age_days = sample_from_distribution(self.stats['account_age_days'])
        followers = sample_from_distribution(self.stats['followers'])
        following = sample_from_distribution(self.stats['following'])
        posts = sample_from_distribution(self.stats['posts'])
        engagement_rate = sample_from_distribution(self.stats['engagement_rate'])
        
        # Ensure correlations (realistic relationships between metrics)
        # More posts should correlate with more followers (for genuine accounts)
        if self.account_type == 'genuine' and posts > 200:
            followers = int(followers * 1.5)
        
        # Bought followers have high followers but low engagement
        if self.account_type == 'bought_followers':
            engagement_rate = max(0.1, engagement_rate * 0.3)
        
        # Generate activity pattern based on account type
        if self.account_type == 'genuine':
            # Normal human activity - varied but consistent
            base_activity = random.randint(15, 40)
            activity_pattern = [
                base_activity + random.randint(-10, 10) for _ in range(7)
            ]
        elif self.account_type == 'bot':
            # Bot-like bursts
            activity_pattern = [random.randint(5, 20) for _ in range(7)]
            activity_pattern[random.randint(0, 6)] = random.randint(80, 150)
        else:
            # Fake/inactive
            activity_pattern = [random.randint(0, 10) for _ in range(7)]
        
        # Generate bio based on account type
        if self.account_type == 'genuine':
            bio_templates = [
                f"📸 Photography enthusiast | 🌍 Traveler",
                f"💼 {random.choice(['Marketing', 'Designer', 'Developer', 'Artist'])}",
                f"🎨 Creative soul | ☕ Coffee lover",
                f"🏋️ Fitness | 🥗 Healthy living"
            ]
            bio = random.choice(bio_templates)
        else:
            bio = "" if random.random() > 0.3 else "Follow for follow 👍"
        
        return {
            'account_age_days': int(account_age_days),
            'followers': int(followers),
            'following': int(following),
            'post_count': int(posts),
            'engagement_rate': round(engagement_rate, 2),
            'bio': bio,
            'activity_pattern': activity_pattern,
            'account_type': self.account_type  # For debugging
        }


class RealisticFacebookGenerator:
    """Generate realistic Facebook profiles based on username analysis"""
    
    def __init__(self, username):
        self.username = username
        self.account_type = 'genuine' if determine_account_type(username) == 'genuine' else 'fake'
        self.stats = FACEBOOK_STATS[self.account_type]
    
    def generate_profile(self):
        """Generate complete realistic profile"""
        account_age_days = sample_from_distribution(self.stats['account_age_days'])
        friends = sample_from_distribution(self.stats['friends'])
        posts = sample_from_distribution(self.stats['posts'])
        engagement_rate = sample_from_distribution(self.stats['engagement_rate'])
        
        # Facebook-specific correlations
        # Older accounts tend to have more friends
        if account_age_days > 2000:
            friends = int(friends * 1.3)
        
        # Generate activity pattern
        if self.account_type == 'genuine':
            base_activity = random.randint(10, 30)
            activity_pattern = [
                base_activity + random.randint(-8, 8) for _ in range(7)
            ]
        else:
            activity_pattern = [random.randint(0, 5) for _ in range(7)]
        
        bio = "" if self.account_type == 'fake' else random.choice([
            f"Lives in {random.choice(['New York', 'London', 'Mumbai', 'Tokyo', 'Paris'])}",
            f"Works at {random.choice(['Tech Company', 'Startup', 'Freelance', 'University'])}",
            "Proud parent | Dog lover",
            "Entrepreneur | Investor"
        ])
        
        return {
            'account_age_days': int(account_age_days),
            'followers': int(friends),  # Facebook uses 'friends' but we map to followers
            'following': int(friends),  # Mutual friends
            'post_count': int(posts),
            'engagement_rate': round(engagement_rate, 2),
            'bio': bio,
            'activity_pattern': activity_pattern,
            'account_type': self.account_type
        }


class RealisticTwitterGenerator:
    """Generate realistic Twitter/X profiles based on username analysis"""
    
    def __init__(self, username):
        self.username = username
        account_type = determine_account_type(username)
        self.account_type = 'bot' if account_type in ['bot', 'fake'] else 'genuine'
        self.stats = TWITTER_STATS[self.account_type]
    
    def generate_profile(self):
        """Generate complete realistic profile"""
        account_age_days = sample_from_distribution(self.stats['account_age_days'])
        followers = sample_from_distribution(self.stats['followers'])
        following = sample_from_distribution(self.stats['following'])
        tweets = sample_from_distribution(self.stats['tweets'])
        engagement_rate = sample_from_distribution(self.stats['engagement_rate'])
        
        # Twitter-specific correlations
        # Bots have very high tweet counts
        if self.account_type == 'bot':
            tweets = int(tweets * random.uniform(1.5, 3.0))
            following = int(following * random.uniform(1.2, 2.0))
        
        # Generate activity pattern
        if self.account_type == 'genuine':
            base_activity = random.randint(20, 50)
            activity_pattern = [
                base_activity + random.randint(-15, 15) for _ in range(7)
            ]
        else:
            # Bot with spam bursts
            activity_pattern = [random.randint(10, 30) for _ in range(7)]
            for _ in range(random.randint(2, 4)):
                activity_pattern[random.randint(0, 6)] = random.randint(100, 180)
        
        bio = "" if self.account_type == 'bot' else random.choice([
            f"💭 Thoughts on tech, life, and everything | {random.choice(['Developer', 'Writer', 'Analyst', 'Enthusiast'])}",
            f"🚀 Building the future | {random.choice(['AI', 'Web3', 'SaaS', 'Crypto'])} enthusiast",
            "Opinions are my own | RT ≠ endorsement",
            f"📍 {random.choice(['SF', 'NYC', 'London', 'Berlin', 'Tokyo'])} | Coffee addict ☕"
        ])
        
        return {
            'account_age_days': int(account_age_days),
            'followers': int(followers),
            'following': int(following),
            'post_count': int(tweets),
            'engagement_rate': round(engagement_rate, 2),
            'bio': bio,
            'activity_pattern': activity_pattern,
            'account_type': self.account_type
        }


def generate_realistic_profile(platform, username):
    """
    Generate realistic profile for given platform and username
    
    Args:
        platform (str): Platform name (instagram/facebook/twitter)
        username (str): Username to generate profile for
        
    Returns:
        dict: Realistic profile data
    """
    if platform == 'instagram':
        generator = RealisticInstagramGenerator(username)
    elif platform == 'facebook':
        generator = RealisticFacebookGenerator(username)
    elif platform == 'twitter':
        generator = RealisticTwitterGenerator(username)
    else:
        raise ValueError(f"Unknown platform: {platform}")
    
    return generator.generate_profile()
