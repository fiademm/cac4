from datetime import datetime
import pytz

def compute_trust_score(context):
    # Base score
    score = 50

    # Device trust
    if context.get('device_trusted'):
        score += 20

    # Risk level adjustment
    risk = context.get('risk_level', 'medium').lower()
    if risk == 'low':
        score += 20
    elif risk == 'high':
        score -= 20

    # Time-based business hours (09:00-17:00 UTC)
    ts = context.get('timestamp') or context.get('environment_time')
    try:
        dt = datetime.fromisoformat(ts.replace('Z', '+00:00'))
        if 9 <= dt.hour < 17:
            score += 10
    except Exception:
        pass

    # Clamp score between 0 and 100
    return max(0, min(100, score))