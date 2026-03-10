import json

def check_confidence(output):

    try:
        data = json.loads(output)

        confidence = int(data.get("confidence",0))

        if confidence > 90:
            return True

    except:
        pass

    return False