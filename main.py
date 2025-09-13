import os
import hashlib
import time
import requests
from flask import Flask, request, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

PIXEL_ID = os.getenv('FACEBOOK_PIXEL_ID')
ACCESS_TOKEN = os.getenv('FACEBOOK_ACCESS_TOKEN')
API_VERSION = 'v18.0'
API_URL = f'https://graph.facebook.com/{API_VERSION}/{PIXEL_ID}/events'

def hash_data(data):
    if data:
        return hashlib.sha256(data.lower().strip().encode()).hexdigest()
    return None

def get_user_agent():
    return request.headers.get('User-Agent', None)

def get_client_ip():
    if 'X-Forwarded-For' in request.headers:
        return request.headers['X-Forwarded-For'].split(',')[0]
    return request.remote_addr

def send_to_facebook(event_data):
    payload = {
        'data': [event_data],
        'access_token': ACCESS_TOKEN
    }
    try:
        response = requests.post(API_URL, json=payload)
        return response.json()
    except Exception as e:
        return {"error": str(e)}

def add_common_user_data(event):
    user_agent = get_user_agent()
    client_ip = get_client_ip()
    # User agent (in chiaro)
    if user_agent:
        event['user_data']['client_user_agent'] = user_agent
    # IP address (in chiaro)
    if client_ip:
        event['user_data']['client_ip_address'] = client_ip

# ---- ENDPOINTS ----

@app.route('/track/purchase', methods=['POST'])
def track_purchase():
    data = request.get_json()
    event = {
        "event_name": "Purchase",
        "event_time": int(time.time()),
        "action_source": "website",
        "user_data": {}
    }
    if data.get('email'):
        event['user_data']['em'] = [hash_data(data['email'])]
    if data.get('phone'):
        event['user_data']['ph'] = [hash_data(data['phone'])]
    add_common_user_data(event)
    custom_data = {}
    if data.get('value'):
        custom_data['value'] = float(data['value'])
    if data.get('currency'):
        custom_data['currency'] = data['currency']
    if data.get('order_id'):
        custom_data['order_id'] = data['order_id']
    if data.get('content_name'):
        custom_data['content_name'] = data['content_name']
    if custom_data:
        event['custom_data'] = custom_data
    result = send_to_facebook(event)
    return jsonify(result)

@app.route('/track/add_to_cart', methods=['POST'])
def track_add_to_cart():
    data = request.get_json()
    event = {
        "event_name": "AddToCart",
        "event_time": int(time.time()),
        "action_source": "website",
        "user_data": {}
    }
    if data.get('email'):
        event['user_data']['em'] = [hash_data(data['email'])]
    add_common_user_data(event)
    result = send_to_facebook(event)
    return jsonify(result)

@app.route('/track/begin_checkout', methods=['POST'])
def track_begin_checkout():
    data = request.get_json()
    event = {
        "event_name": "InitiateCheckout",
        "event_time": int(time.time()),
        "action_source": "website",
        "user_data": {}
    }
    if data.get('email'):
        event['user_data']['em'] = [hash_data(data['email'])]
    add_common_user_data(event)
    result = send_to_facebook(event)
    return jsonify(result)

@app.route('/track/add_payment_info', methods=['POST'])
def track_add_payment_info():
    data = request.get_json()
    event = {
        "event_name": "AddPaymentInfo",
        "event_time": int(time.time()),
        "action_source": "website",
        "user_data": {}
    }
    if data.get('email'):
        event['user_data']['em'] = [hash_data(data['email'])]
    add_common_user_data(event)
    result = send_to_facebook(event)
    return jsonify(result)

@app.route('/track/contact', methods=['POST'])
def track_contact():
    data = request.get_json()
    event = {
        "event_name": "Contact",
        "event_time": int(time.time()),
        "action_source": "website",
        "user_data": {}
    }
    if data.get('email'):
        event['user_data']['em'] = [hash_data(data['email'])]
    if data.get('phone'):
        event['user_data']['ph'] = [hash_data(data['phone'])]
    add_common_user_data(event)
    result = send_to_facebook(event)
    return jsonify(result)

@app.route('/track/find_location', methods=['POST'])
def track_find_location():
    data = request.get_json()
    event = {
        "event_name": "FindLocation",
        "event_time": int(time.time()),
        "action_source": "website",
        "user_data": {}
    }
    if data.get('email'):
        event['user_data']['em'] = [hash_data(data['email'])]
    add_common_user_data(event)
    result = send_to_facebook(event)
    return jsonify(result)

@app.route('/track/search', methods=['POST'])
def track_search():
    data = request.get_json()
    event = {
        "event_name": "Search",
        "event_time": int(time.time()),
        "action_source": "website",
        "user_data": {}
    }
    if data.get('email'):
        event['user_data']['em'] = [hash_data(data['email'])]
    add_common_user_data(event)
    result = send_to_facebook(event)
    return jsonify(result)

@app.route('/track/view_content', methods=['POST'])
def track_view_content():
    data = request.get_json()
    event = {
        "event_name": "ViewContent",
        "event_time": int(time.time()),
        "action_source": "website",
        "user_data": {}
    }
    if data.get('email'):
        event['user_data']['em'] = [hash_data(data['email'])]
    if data.get('content_name'):
        event.setdefault('custom_data', {})['content_name'] = data['content_name']
    add_common_user_data(event)
    result = send_to_facebook(event)
    return jsonify(result)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "OK"})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    app.run(host='0.0.0.0', port=port, debug=False)