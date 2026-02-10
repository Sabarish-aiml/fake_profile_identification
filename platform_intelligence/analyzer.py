"""
Cross-platform analyzer for aggregating and scoring multi-platform results
Now enhanced with username analysis and research-based patterns
"""
import re
from .username_analyzer import calculate_username_risk_score


def calculate_platform_risk_score(platform_name, profile_data, username_variant):
    """
    Calculate risk score for a single platform based on profile data AND username analysis
    
    Args:
        platform_name (str): Name of the platform
        profile_data (dict): Profile metadata
        username_variant (str): Username found on platform
        
    Returns:
        tuple: (risk_score, label) where risk_score is 0-100 and label is GENUINE/SUSPICIOUS/FAKE
    """
    if not profile_data:
        return 0, "UNKNOWN"
    
    # Start with username-based risk score (0-100)
    username_risk, username_details = calculate_username_risk_score(username_variant)
    risk_score = username_risk * 0.4  # Username contributes 40% of initial score
    
    # Username pattern analysis (MORE AGGRESSIVE)
    if re.search(r'\d{4,}', username_variant):  # 4+ consecutive numbers
        risk_score += 25
    elif re.search(r'\d{3,}', username_variant):  # 3+ consecutive numbers
        risk_score += 18
    elif re.search(r'\d', username_variant):  # Any numbers
        risk_score += 8
    
    if re.search(r'[_\.]{2,}', username_variant):  # Double underscores/dots
        risk_score += 15
    
    if 'official' in username_variant.lower():
        risk_score += 25  # Increased from 20
    if 'real' in username_variant.lower():
        risk_score += 25
    if 'bot' in username_variant.lower():
        risk_score += 35  # Very suspicious
    if 'fake' in username_variant.lower():
        risk_score += 40
    
    # Check for random-looking patterns
    if re.search(r'[a-z]{2,}\d+[a-z]{2,}', username_variant.lower()):
        risk_score += 12
    
    # Account age analysis (MORE STRICT)
    account_age = profile_data.get('account_age_days', 0)
    if account_age < 30:  # Less than 1 month
        risk_score += 30
    elif account_age < 90:  # Less than 3 months
        risk_score += 20
    elif account_age < 180:  # Less than 6 months
        risk_score += 10
    elif account_age < 365:  # Less than 1 year
        risk_score += 5
    
    # Follower/Following ratio analysis (MORE AGGRESSIVE)
    followers = profile_data.get('followers', 0)
    following = profile_data.get('following', 0)
    
    if following > 0:
        ratio = followers / following
        if ratio < 0.05:  # Following way more than followers
            risk_score += 30
        elif ratio < 0.2:
            risk_score += 20
        elif ratio > 20:  # Suspicious high follower count
            if followers < 5000:  # But not actually popular
                risk_score += 20
            elif followers > 100000 and following < 100:
                risk_score += 15  # Possible bot/fake influencer
    
    # Post count analysis (MORE NUANCED)
    post_count = profile_data.get('post_count', 0)
    if post_count < 5:
        risk_score += 25
    elif post_count < 10:
        risk_score += 15
    elif post_count > 50000:  # Extremely high post count
        risk_score += 20
    elif post_count > 20000:
        risk_score += 12
    
    # Engagement rate analysis (MORE STRICT)
    engagement_rate = profile_data.get('engagement_rate', 0)
    if engagement_rate < 0.3:  # Very low engagement
        risk_score += 20
    elif engagement_rate < 0.8:
        risk_score += 12
    elif engagement_rate > 20:  # Suspiciously high engagement
        risk_score += 18
    elif engagement_rate > 10:
        risk_score += 10
    
    # Activity pattern analysis (ENHANCED)
    activity_pattern = profile_data.get('activity_pattern', [])
    if activity_pattern:
        avg_activity = sum(activity_pattern) / len(activity_pattern)
        max_activity = max(activity_pattern)
        min_activity = min(activity_pattern)
        
        # Check for bot-like bursts
        if max_activity > avg_activity * 6:
            risk_score += 20
        elif max_activity > avg_activity * 4:
            risk_score += 12
        
        # Check for suspiciously consistent activity
        if max_activity - min_activity < 3 and avg_activity > 5:
            risk_score += 15  # Too consistent = bot
    
    # Platform-specific adjustments (ENHANCED)
    if platform_name == 'instagram':
        # Instagram influencer anomalies
        if followers > 50000 and engagement_rate < 1.5:
            risk_score += 25  # Likely bought followers
        elif followers > 10000 and engagement_rate < 0.8:
            risk_score += 18
        
        # Check for fake influencer patterns
        if followers > 5000 and post_count < 20:
            risk_score += 20
    
    elif platform_name == 'facebook':
        # Facebook friend count anomalies
        if followers > 4500:  # Near Facebook friend limit
            risk_score += 15
        
        # Old account with very low activity
        if account_age > 2000 and post_count < 50:
            risk_score += 12
    
    elif platform_name == 'twitter':
        # Twitter bot patterns
        if post_count > 50000:
            risk_score += 20
        elif post_count > 20000:
            risk_score += 12
        
        if following > 5000 and followers < 100:
            risk_score += 30
        elif following > 2000 and followers < 200:
            risk_score += 20
        
        # Check for spam patterns
        if post_count > 10000 and account_age < 365:
            risk_score += 25  # Too many tweets too fast
    
    # Cap risk score at 100
    risk_score = min(risk_score, 100)
    
    # Determine label (ADJUSTED THRESHOLDS)
    if risk_score < 25:
        label = "GENUINE"
    elif risk_score < 55:
        label = "SUSPICIOUS"
    else:
        label = "FAKE"
    
    return risk_score, label


def analyze_cross_platform(platform_results):
    """
    Analyze results across all platforms and compute aggregated scores
    
    Args:
        platform_results (list): List of platform scraping results
        
    Returns:
        dict: Aggregated analysis with overall verdict
    """
    platform_scores = []
    platforms_found = 0
    total_platforms = len(platform_results)
    
    analyzed_platforms = []
    
    for result in platform_results:
        platform_name = result['platform']
        found = result['found']
        username_variant = result.get('username_variant')
        profile_data = result.get('profile_data')
        
        if found:
            platforms_found += 1
            risk_score, label = calculate_platform_risk_score(
                platform_name, profile_data, username_variant
            )
        else:
            risk_score = 0
            label = "NOT_FOUND"
        
        platform_scores.append(risk_score)
        
        analyzed_platforms.append({
            'platform': platform_name,
            'found': found,
            'username_variant': username_variant,
            'risk_score': risk_score,
            'label': label,
            'profile_data': profile_data,
        })
    
    # Calculate weighted overall risk score
    if platforms_found > 0:
        # Only consider platforms where account was found
        found_scores = [p['risk_score'] for p in analyzed_platforms if p['found']]
        overall_risk_score = sum(found_scores) / len(found_scores)
    else:
        overall_risk_score = 0
    
    # Cross-platform consistency check
    if platforms_found >= 2:
        # Check if risk scores are consistent across platforms
        found_scores = [p['risk_score'] for p in analyzed_platforms if p['found']]
        score_variance = max(found_scores) - min(found_scores)
        
        # High variance suggests inconsistent behavior across platforms
        if score_variance > 40:
            overall_risk_score += 10
    
    # Adjust based on number of platforms found
    if platforms_found == 0:
        overall_verdict = "UNKNOWN"
        overall_risk_score = 0
    elif platforms_found == 1:
        # Only one platform - less confidence
        overall_verdict = analyzed_platforms[[p['found'] for p in analyzed_platforms].index(True)]['label']
    else:
        # Multiple platforms - more confident verdict
        if overall_risk_score < 25:
            overall_verdict = "GENUINE"
        elif overall_risk_score < 55:
            overall_verdict = "SUSPICIOUS"
        else:
            overall_verdict = "FAKE"
    
    overall_risk_score = min(overall_risk_score, 100)
    
    return {
        'platforms': analyzed_platforms,
        'overall_risk_score': round(overall_risk_score, 1),
        'overall_verdict': overall_verdict,
        'platforms_found': platforms_found,
        'total_platforms': total_platforms,
    }
