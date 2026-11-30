import re
import unicodedata


CATEGORIES = [
    'Water Leakage',
    'Drinking Water',
    'Garbage',
    'Sewage',
    'Road',
    'Street Light',
    'Other',
]

CATEGORY_KEYWORDS = {
    'Water Leakage': (
        'water leak', 'leakage', 'leaking pipe', 'pipe burst', 'ನೀರು ಸೋರಿಕೆ',
        'ಪೈಪ್ ಒಡೆದು', 'पानी रिसाव', 'पाइप लीक',
    ),
    'Drinking Water': (
        'drinking water', 'potable water', 'water supply', 'no water', 'ಕುಡಿಯುವ ನೀರು',
        'ಕುಡಿಯಲು ನೀರು', 'ಪेयजल', 'पीने का पानी', 'पानी नहीं',
    ),
    'Garbage': (
        'garbage', 'waste collection', 'litter', 'trash', 'ಕಸ', 'ಕಸ ಸಂಗ್ರಹ',
        'कचरा', 'कूड़ा',
    ),
    'Sewage': (
        'sewage', 'sewer', 'drain', 'drainage', 'blocked drain', 'overflow',
        'ಚರಂಡಿ', 'ಒಳಚರಂಡಿ', 'नाली', 'सीवर', 'गटर',
    ),
    'Road': (
        'pothole', 'road damage', 'broken road', 'road is damaged', 'ರಸ್ತೆ', 'ಗುಂಡಿ',
        'सड़क', 'गड्ढा',
    ),
    'Street Light': (
        'streetlight', 'street light', 'lamp post', 'street lamp', 'light is not working',
        'ಬೀದಿ ದೀಪ', 'ಬೀದಿ ಲೈಟ್', 'स्ट्रीट लाइट', 'खंभे की लाइट',
    ),
}

DEPARTMENTS = {
    'Water Leakage': 'Water services',
    'Drinking Water': 'Water services',
    'Garbage': 'Sanitation',
    'Sewage': 'Sanitation',
    'Road': 'Roads and public works',
    'Street Light': 'Electrical services',
    'Other': 'General civic services',
}

WORKER_CATEGORY = {
    'Water Leakage': 'Water Leakage',
    'Drinking Water': 'Water Leakage',
    'Garbage': 'Garbage',
    'Sewage': 'Sewage',
    'Road': 'Road',
    'Street Light': 'Street Light',
    'Other': 'Other',
}

HIGH_PRIORITY_TERMS = (
    'emergency', 'urgent', 'danger', 'accident', 'contaminated', 'open manhole',
    'electrocution', 'fire', 'ತುರ್ತು', 'ಅಪಾಯ', 'ಮಾಲಿನ್ಯ', 'आपातकाल', 'खतरा',
    'दूषित पानी',
)


def normalize_text(value):
    return unicodedata.normalize('NFKC', str(value or '')).casefold().strip()


def suggest_category(text):
    normalized = normalize_text(text)
    ranked = []
    for category, keywords in CATEGORY_KEYWORDS.items():
        hits = sum(1 for keyword in keywords if normalize_text(keyword) in normalized)
        if hits:
            ranked.append((hits, category))
    if not ranked:
        return 'Other', 0.0
    hits, category = max(ranked, key=lambda item: (item[0], -CATEGORIES.index(item[1])))
    return category, min(0.95, 0.55 + hits * 0.12)


def classify_priority(text):
    normalized = normalize_text(text)
    if any(normalize_text(term) in normalized for term in HIGH_PRIORITY_TERMS):
        return 'High'
    if any(term in normalized for term in ('overflow', 'blocked', 'not working', 'no water')):
        return 'Medium'
    return 'Low'


def text_similarity(left, right):
    left_words = set(re.findall(r'[^\W_]{3,}', normalize_text(left)))
    right_words = set(re.findall(r'[^\W_]{3,}', normalize_text(right)))
    if not left_words or not right_words:
        return 0.0
    return len(left_words & right_words) / len(left_words | right_words)


def complaint_reference(complaint_id):
    return 'CF-{0:06d}'.format(int(complaint_id))


def parse_complaint_reference(value):
    digits = re.sub(r'\D', '', str(value or ''))
    return int(digits) if digits else None
