"""
Username variant generator for multi-platform account discovery
"""
import re

def generate_username_variants(base_username):
    """
    Generate platform-specific username variations
    
    Args:
        base_username (str): Original username to generate variants from
        
    Returns:
        list: List of username variants
    """
    variants = set()
    
    # Original
    variants.add(base_username)
    
    # Remove underscores
    no_underscore = base_username.replace('_', '')
    if no_underscore != base_username:
        variants.add(no_underscore)
    
    # Replace underscores with dots
    with_dots = base_username.replace('_', '.')
    if with_dots != base_username:
        variants.add(with_dots)
    
    # Add common number suffixes
    for suffix in ['1999', '2000', '123', '01', '99']:
        variants.add(f"{base_username}{suffix}")
        variants.add(f"{base_username}_{suffix}")
    
    # Add "official" suffix variations
    variants.add(f"{base_username}_official")
    variants.add(f"{base_username}__official")
    variants.add(f"official_{base_username}")
    
    # Double underscore variant
    double_underscore = base_username.replace('_', '__')
    if double_underscore != base_username:
        variants.add(double_underscore)
    
    # Add "real" prefix/suffix
    variants.add(f"real_{base_username}")
    variants.add(f"{base_username}_real")
    
    # Remove numbers from original and add back
    base_no_numbers = re.sub(r'\d+', '', base_username)
    if base_no_numbers != base_username and base_no_numbers:
        variants.add(base_no_numbers)
        variants.add(f"{base_no_numbers}_1")
    
    # Limit to most relevant variants (top 8-10)
    variant_list = list(variants)[:10]
    
    return variant_list
