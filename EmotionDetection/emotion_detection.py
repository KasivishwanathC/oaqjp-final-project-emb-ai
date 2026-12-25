import requests

def emotion_detector(text_to_analyze):

    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'

    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }

    input_json = {
        "raw_document": {
            "text": text_to_analyze
        }
    }

    response = requests.post(url, json=input_json, headers=headers)

    json_resp = response.json()
    
    result = json_resp['emotionPredictions'][0]['emotion']

    dominant_emotion = ''
    high_score = 0
    for key,value in result.items():
        if value > high_score:
            dominant_emotion = key
            high_score = value
    result['dominant_emotion'] = dominant_emotion
    return result