import json

def validate_json(text):

    try:
        json.loads(text)
        return True
    except:
        return False