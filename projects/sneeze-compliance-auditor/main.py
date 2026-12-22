import sys

def analyze_sneezes(sneeze_data: str) -> dict:
    """
    Analyze sneeze timestamps and durations to assign ratings.
    Returns a dict with events and a summary.
    """
    events = []
    hour_count = {}
    
    for line in sneeze_data.strip().split('\n'):
        line = line.strip()
        if not line:
            continue
        
        parts = line.split(' ', 1)
        if len(parts) != 2:
            continue
        
        timestamp, duration_str = parts
        
        # Parse duration
        try:
            duration = float(duration_str)
        except ValueError:
            duration = 0.0
        
        # Extract hour from timestamp
        try:
            hour = int(timestamp.split(':')[0])
        except ValueError:
            hour = 0
        
        # Count sneezes per hour
        hour_count[hour] = hour_count.get(hour, 0) + 1
        
        # Add event with rating
        if duration > 10.0:
            rating = 'critical'
        else:
            rating = 'minor'
        
        events.append({
            'timestamp': timestamp,
            'duration': duration,
            'rating': rating
        })
    
    # Check if any hour has more than 3 sneezes
    exceeds_three = any(count > 3 for count in hour_count.values())
    
    return {
        'events': events,
        'summary': {
            'exceeds_three_per_hour': exceeds_three
        }
    }

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python main.py <sneeze_data>')
        sys.exit(1)
    
    data = sys.argv[1]
    result = analyze_sneezes(data)
    print(result)