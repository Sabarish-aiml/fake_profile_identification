"""
Advanced username analysis using entropy, pattern matching, and linguistic analysis
"""
import re
import math
from .research_data import (
    COMMON_FIRST_NAMES, COMMON_LAST_NAMES, BOT_PATTERNS, 
    SUSPICIOUS_SUFFIXES, ENTROPY_THRESHOLDS
)


def calculate_shannon_entropy(username):
    """
    Calculate Shannon entropy of username to detect randomness
    Higher entropy = more random (possible bot)
    Lower entropy = repetitive patterns (possible fake)
    
    Args:
        username (str): Username to analyze
        
    Returns:
        float: Shannon entropy value
    """
    if not username:
        return 0.0
    
    # Count character frequencies
    char_freq = {}
    for char in username.lower():
        char_freq[char] = char_freq.get(char, 0) + 1
    
    # Calculate entropy
    entropy = 0.0
    length = len(username)
    
    for count in char_freq.values():
        probability = count / length
        if probability > 0:
            entropy -= probability * math.log2(probability)
    
    return entropy


def contains_real_name(username):
    """
    Check if username contains common real names
    
    Args:
        username (str): Username to check
        
    Returns:
        bool: True if contains real name
    """
    username_lower = username.lower()
    
    # Remove common separators
    cleaned = re.sub(r'[_\.\-\d]', '', username_lower)
    
    # Check for common names
    for first_name in COMMON_FIRST_NAMES:
        if first_name in cleaned:
            return True
    
    for last_name in COMMON_LAST_NAMES:
        if last_name in cleaned:
            return True
    
    return False


def detect_bot_patterns(username):
    """
    Detect known bot/fake account patterns
    
    Args:
        username (str): Username to analyze
        
    Returns:
        tuple: (is_bot_pattern, matched_patterns)
    """
    username_lower = username.lower()
    matched_patterns = []
    
    # Check for bot keywords
    for pattern in BOT_PATTERNS:
        if pattern in username_lower:
            matched_patterns.append(pattern)
    
    # Check for suspicious suffixes
    for suffix in SUSPICIOUS_SUFFIXES:
        if username_lower.endswith(suffix):
            matched_patterns.append(f"suffix:{suffix}")
    
    return len(matched_patterns) > 0, matched_patterns


def analyze_number_patterns(username):
    """
    Analyze number patterns in username
    
    Args:
        username (str): Username to analyze
        
    Returns:
        dict: Analysis results
    """
    # Find all number sequences
    number_sequences = re.findall(r'\d+', username)
    
    if not number_sequences:
        return {
            'has_numbers': False,
            'number_count': 0,
            'long_sequences': False,
            'year_pattern': False,
            'sequential': False
        }
    
    total_digits = sum(len(seq) for seq in number_sequences)
    longest_sequence = max(len(seq) for seq in number_sequences)
    
    # Check for year patterns (1990-2024)
    year_pattern = any(
        1990 <= int(seq) <= 2024 
        for seq in number_sequences 
        if len(seq) == 4
    )
    
    # Check for sequential numbers (123, 456, etc.)
    sequential = any(
        all(int(seq[i]) + 1 == int(seq[i+1]) for i in range(len(seq)-1))
        for seq in number_sequences
        if len(seq) >= 3
    )
    
    return {
        'has_numbers': True,
        'number_count': total_digits,
        'long_sequences': longest_sequence >= 4,
        'year_pattern': year_pattern,
        'sequential': sequential,
        'sequences': number_sequences
    }


def analyze_character_distribution(username):
    """
    Analyze character type distribution
    
    Args:
        username (str): Username to analyze
        
    Returns:
        dict: Character distribution analysis
    """
    total_chars = len(username)
    if total_chars == 0:
        return {}
    
    letters = sum(1 for c in username if c.isalpha())
    digits = sum(1 for c in username if c.isdigit())
    special = sum(1 for c in username if not c.isalnum())
    
    return {
        'letter_ratio': letters / total_chars,
        'digit_ratio': digits / total_chars,
        'special_ratio': special / total_chars,
        'length': total_chars
    }


def calculate_username_risk_score(username):
    """
    Calculate comprehensive risk score based on username analysis
    
    Args:
        username (str): Username to analyze
        
    Returns:
        tuple: (risk_score, analysis_details)
    """
    risk_score = 0
    details = {}
    
    # 1. Entropy analysis
    entropy = calculate_shannon_entropy(username)
    details['entropy'] = round(entropy, 2)
    
    if entropy < ENTROPY_THRESHOLDS['very_low']:
        risk_score += 25  # Very repetitive
        details['entropy_verdict'] = 'very_low'
    elif entropy < ENTROPY_THRESHOLDS['low']:
        risk_score += 15
        details['entropy_verdict'] = 'low'
    elif entropy > ENTROPY_THRESHOLDS['very_high']:
        risk_score += 20  # Too random
        details['entropy_verdict'] = 'very_high'
    else:
        details['entropy_verdict'] = 'normal'
    
    # 2. Real name detection
    has_real_name = contains_real_name(username)
    details['has_real_name'] = has_real_name
    if not has_real_name:
        risk_score += 10
    
    # 3. Bot pattern detection
    is_bot, bot_patterns = detect_bot_patterns(username)
    details['bot_patterns'] = bot_patterns
    if is_bot:
        risk_score += 30 * len(bot_patterns)  # Severe penalty
    
    # 4. Number pattern analysis
    number_analysis = analyze_number_patterns(username)
    details['number_analysis'] = number_analysis
    
    if number_analysis['has_numbers']:
        if number_analysis['long_sequences']:
            risk_score += 25
        elif number_analysis['number_count'] >= 3:
            risk_score += 15
        
        if number_analysis['sequential']:
            risk_score += 12
        
        if number_analysis['year_pattern']:
            risk_score += 8  # Moderate risk
    
    # 5. Character distribution
    char_dist = analyze_character_distribution(username)
    details['char_distribution'] = char_dist
    
    if char_dist.get('digit_ratio', 0) > 0.4:  # More than 40% digits
        risk_score += 20
    
    if char_dist.get('special_ratio', 0) > 0.3:  # Too many special chars
        risk_score += 15
    
    if char_dist.get('length', 0) < 4:  # Too short
        risk_score += 15
    elif char_dist.get('length', 0) > 20:  # Too long
        risk_score += 10
    
    # Cap at 100
    risk_score = min(risk_score, 100)
    
    return risk_score, details


def get_username_verdict(risk_score):
    """
    Get verdict based on username risk score
    
    Args:
        risk_score (int): Risk score 0-100
        
    Returns:
        str: GENUINE, SUSPICIOUS, or FAKE
    """
    if risk_score < 20:
        return "GENUINE"
    elif risk_score < 50:
        return "SUSPICIOUS"
    else:
        return "FAKE"
