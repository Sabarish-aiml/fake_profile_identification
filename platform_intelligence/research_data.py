"""
Research-based data and statistical distributions for realistic profile generation
Based on 2024 social media research and industry reports
"""

# Common first names for realistic profile generation
COMMON_FIRST_NAMES = [
    'james', 'mary', 'john', 'patricia', 'robert', 'jennifer', 'michael', 'linda',
    'william', 'barbara', 'david', 'elizabeth', 'richard', 'susan', 'joseph', 'jessica',
    'thomas', 'sarah', 'charles', 'karen', 'christopher', 'nancy', 'daniel', 'lisa',
    'matthew', 'betty', 'anthony', 'margaret', 'mark', 'sandra', 'donald', 'ashley',
    'steven', 'kimberly', 'paul', 'emily', 'andrew', 'donna', 'joshua', 'michelle',
    'priya', 'rahul', 'amit', 'neha', 'ravi', 'anjali', 'arjun', 'pooja', 'vikram', 'sneha',
    'carlos', 'maria', 'jose', 'ana', 'luis', 'carmen', 'juan', 'rosa', 'miguel', 'laura',
    'ahmed', 'fatima', 'mohammed', 'aisha', 'ali', 'zainab', 'omar', 'mariam', 'hassan', 'noor'
]

# Common last names
COMMON_LAST_NAMES = [
    'smith', 'johnson', 'williams', 'brown', 'jones', 'garcia', 'miller', 'davis',
    'rodriguez', 'martinez', 'hernandez', 'lopez', 'gonzalez', 'wilson', 'anderson', 'thomas',
    'sharma', 'kumar', 'singh', 'patel', 'gupta', 'khan', 'verma', 'mehta', 'shah', 'reddy',
    'chen', 'wang', 'li', 'zhang', 'liu', 'yang', 'huang', 'zhao', 'wu', 'zhou',
    'kim', 'lee', 'park', 'choi', 'jung', 'kang', 'cho', 'yoon', 'jang', 'lim'
]

# Bot/Fake account username patterns (high risk)
BOT_PATTERNS = [
    'bot', 'fake', 'spam', 'promo', 'official', 'real', 'verified', 'admin',
    'support', 'help', 'service', 'team', 'staff', 'account', 'user', 'member'
]

# Suspicious username suffixes
SUSPICIOUS_SUFFIXES = [
    '_official', '_real', '_verified', '_pro', '_vip', '_premium', '_elite',
    '_1', '_2', '_3', '_123', '_2020', '_2021', '_2022', '_2023', '_2024'
]

# Instagram Statistics (2024 Research Data)
INSTAGRAM_STATS = {
    'genuine': {
        'followers': {'min': 100, 'max': 1000, 'mean': 400, 'std': 250},
        'following': {'min': 150, 'max': 800, 'mean': 450, 'std': 200},
        'posts': {'min': 20, 'max': 500, 'mean': 150, 'std': 100},
        'engagement_rate': {'min': 1.0, 'max': 5.0, 'mean': 2.5, 'std': 1.0},
        'account_age_days': {'min': 365, 'max': 3650, 'mean': 1500, 'std': 600},
        'posts_per_week': {'min': 2, 'max': 7, 'mean': 4, 'std': 2}
    },
    'fake': {
        'followers': {'min': 0, 'max': 100, 'mean': 25, 'std': 30},  # Or bought: 10k-100k
        'following': {'min': 500, 'max': 5000, 'mean': 2000, 'std': 1000},
        'posts': {'min': 0, 'max': 15, 'mean': 5, 'std': 5},
        'engagement_rate': {'min': 0.0, 'max': 0.5, 'mean': 0.2, 'std': 0.2},
        'account_age_days': {'min': 1, 'max': 180, 'mean': 60, 'std': 50},
        'posts_per_week': {'min': 0, 'max': 1, 'mean': 0.5, 'std': 0.5}
    },
    'bought_followers': {
        'followers': {'min': 10000, 'max': 100000, 'mean': 30000, 'std': 20000},
        'following': {'min': 50, 'max': 500, 'mean': 200, 'std': 150},
        'posts': {'min': 5, 'max': 50, 'mean': 20, 'std': 15},
        'engagement_rate': {'min': 0.1, 'max': 0.8, 'mean': 0.3, 'std': 0.2},
        'account_age_days': {'min': 90, 'max': 730, 'mean': 300, 'std': 200},
        'posts_per_week': {'min': 1, 'max': 5, 'mean': 3, 'std': 1.5}
    }
}

# Facebook Statistics (2024 Research Data)
FACEBOOK_STATS = {
    'genuine': {
        'friends': {'min': 150, 'max': 600, 'mean': 350, 'std': 150},
        'posts': {'min': 50, 'max': 1000, 'mean': 300, 'std': 250},
        'engagement_rate': {'min': 0.5, 'max': 3.0, 'mean': 1.5, 'std': 0.8},
        'account_age_days': {'min': 1825, 'max': 5475, 'mean': 3650, 'std': 1000},  # 5-15 years
        'posts_per_week': {'min': 1, 'max': 5, 'mean': 2, 'std': 1}
    },
    'fake': {
        'friends': {'min': 0, 'max': 50, 'mean': 20, 'std': 20},
        'posts': {'min': 0, 'max': 20, 'mean': 5, 'std': 8},
        'engagement_rate': {'min': 0.0, 'max': 0.3, 'mean': 0.1, 'std': 0.1},
        'account_age_days': {'min': 1, 'max': 180, 'mean': 45, 'std': 50},
        'posts_per_week': {'min': 0, 'max': 1, 'mean': 0.3, 'std': 0.4}
    }
}

# Twitter/X Statistics (2024 Research Data)
TWITTER_STATS = {
    'genuine': {
        'followers': {'min': 50, 'max': 1000, 'mean': 300, 'std': 250},
        'following': {'min': 100, 'max': 1000, 'mean': 400, 'std': 250},
        'tweets': {'min': 100, 'max': 10000, 'mean': 2000, 'std': 2000},
        'engagement_rate': {'min': 0.5, 'max': 4.0, 'mean': 1.5, 'std': 1.0},
        'account_age_days': {'min': 365, 'max': 5475, 'mean': 2000, 'std': 1000},
        'tweets_per_day': {'min': 1, 'max': 10, 'mean': 3, 'std': 2}
    },
    'bot': {
        'followers': {'min': 0, 'max': 100, 'mean': 30, 'std': 40},
        'following': {'min': 1000, 'max': 5000, 'mean': 2500, 'std': 1000},
        'tweets': {'min': 10000, 'max': 100000, 'mean': 40000, 'std': 25000},
        'engagement_rate': {'min': 0.0, 'max': 0.3, 'mean': 0.1, 'std': 0.1},
        'account_age_days': {'min': 30, 'max': 365, 'mean': 150, 'std': 100},
        'tweets_per_day': {'min': 50, 'max': 200, 'mean': 100, 'std': 50}
    }
}

# Username entropy thresholds (Shannon entropy)
ENTROPY_THRESHOLDS = {
    'very_low': 2.0,    # Likely fake (e.g., "aaaa1234")
    'low': 2.5,         # Suspicious
    'normal': 3.0,      # Normal human names
    'high': 4.0,        # Complex but realistic
    'very_high': 4.5    # Random/bot-like
}

# Follower/Following ratio thresholds
RATIO_THRESHOLDS = {
    'bot_following_spam': 0.05,      # Following >> Followers (bot)
    'suspicious_low': 0.2,           # Low ratio
    'normal_min': 0.5,               # Normal range start
    'normal_max': 2.0,               # Normal range end
    'suspicious_high': 10.0,         # High ratio (possible bought followers)
    'fake_influencer': 20.0          # Very high (likely fake)
}

# Engagement rate thresholds (%)
ENGAGEMENT_THRESHOLDS = {
    'dead_account': 0.1,
    'very_low': 0.5,
    'low': 1.0,
    'normal_min': 1.5,
    'normal_max': 5.0,
    'high': 10.0,
    'suspicious_high': 15.0,
    'fake_high': 20.0
}

# Post frequency thresholds (per week)
POST_FREQUENCY_THRESHOLDS = {
    'inactive': 0.5,
    'low': 1.0,
    'normal_min': 2.0,
    'normal_max': 7.0,
    'high': 14.0,
    'spam': 30.0
}
