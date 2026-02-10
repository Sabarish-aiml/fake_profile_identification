"""
Utility functions for profile detection
"""
import re
import random

def analyze_profile(username):
    """
    Simulate profile analysis and return detection result
    
    Args:
        username (str): The username to analyze
        
    Returns:
        tuple: (result, confidence) where result is 'fake' or 'genuine' 
               and confidence is a float between 0 and 100
    """
    # Initialize base confidence
    confidence = 50.0
    fake_indicators = 0
    
    # Check for numbers in username (common in fake profiles)
    if re.search(r'\d{3,}', username):
        fake_indicators += 2
        confidence += 15
    elif re.search(r'\d', username):
        fake_indicators += 1
        confidence += 8
    
    # Check for excessive special characters
    special_chars = len(re.findall(r'[_\-\.]', username))
    if special_chars > 2:
        fake_indicators += 2
        confidence += 12
    elif special_chars > 0:
        fake_indicators += 1
        confidence += 5
    
    # Check username length (very short or very long can be suspicious)
    if len(username) < 4:
        fake_indicators += 1
        confidence += 10
    elif len(username) > 20:
        fake_indicators += 1
        confidence += 8
    
    # Check for random character patterns
    if re.search(r'[a-z]{10,}[0-9]{4,}', username.lower()):
        fake_indicators += 2
        confidence += 18
    
    # Check for common fake patterns
    fake_patterns = [
        r'fake', r'test', r'bot', r'spam', r'promo',
        r'official', r'verified', r'real'
    ]
    for pattern in fake_patterns:
        if re.search(pattern, username.lower()):
            fake_indicators += 3
            confidence += 20
            break
    
    # Add some randomness to make it more realistic
    random_factor = random.uniform(-5, 5)
    confidence += random_factor
    
    # Determine result based on indicators
    if fake_indicators >= 3:
        result = 'fake'
        confidence = min(confidence, 95)  # Cap at 95%
    elif fake_indicators >= 1:
        result = 'fake'
        confidence = min(confidence, 85)
    else:
        result = 'genuine'
        confidence = 100 - confidence  # Invert for genuine
        confidence = max(confidence, 60)  # Minimum 60% for genuine
    
    # Ensure confidence is in valid range
    confidence = max(min(confidence, 99), 55)
    
    return result, round(confidence, 1)
