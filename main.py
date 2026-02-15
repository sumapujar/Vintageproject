
from flask import Flask, render_template, request, jsonify
import requests
import random

app = Flask(__name__)


@app.route('/mypage')
def mypage():
    return render_template('mypage.html')

FAST2SMS_API_KEY = "YOUR_API_KEY_HERE"
otp_storage = {}

def generate_otp():
    """Generate 6-digit OTP"""
    return str(random.randint(100000, 999999))


def getOTP(phone, otp):
    url = "https://www.fast2sms.com/dev/bulkV2"
    
    payload = {
        "message": f"Your OTP is {otp}",
        "language": "english",
        "route": "q",
        "numbers": phone
    }
    
    headers = {
        'authorization': FAST2SMS_API_KEY,  # Get from fast2sms.com
        'Content-Type': "application/json"
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        return response.json()
    except Exception as e:
        return {"return": False, "message": str(e)}

@app.route('/')
def home():
    return render_template('vintagecars.html')


@app.route('/api/getOTP', methods=['POST'])
def send_otp():
    phone = request.json.get('phone')
    otp = generate_otp()  # Your OTP generation
    
    # Send real SMS
    result = getOTP(phone, otp)
    
    if result.get('return'):
        return jsonify({'success': True, 'message': 'OTP sent'})
    else:
        return jsonify({'success': False, 'message': 'Failed to send OTP'})



if __name__ == '__main__':
    app.run(debug=True, port=5000)
