from flask import Flask, request, jsonify
import requests
import uuid

app = Flask(__name__)

def get_ff_jwt(uid, password):
    """
    Simulates the Garena Free Fire Guest Login handshake.
    Note: 'X-GA-SDK-VERSION' and 'app_id' may need updates after major game patches.
    """
    # Garena Auth Endpoint
    url = "https://auth.freefiremobile.com/v1/login" 
    
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Dalvik/2.1.0 (Linux; Android 11; Build/RP1A.200720.011)",
        "X-GA-SDK-VERSION": "4.12.0", 
    }

    # Guest Login Payload
    payload = {
        "device_id": str(uuid.uuid4()), 
        "account": uid,
        "password": password,
        "account_type": 1, # Type 1 is Guest
        "app_id": 100067,
    }

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=15)
        
        # If Garena returns a non-200 status
        if response.status_code != 200:
            return {"status": "error", "message": f"Garena Server Error: {response.status_code}"}
            
        data = response.json()
        
        if "access_token" in data:
            return {
                "status": "success", 
                "token": data["access_token"],
                "account_id": data.get("account_id")
            }
        else:
            # Captures specific errors like 'Wrong Password' or 'Account Banned'
            return {"status": "error", "message": data.get("error_msg", "Login Failed")}
            
    except Exception as e:
        return {"status": "error", "message": f"Connection Error: {str(e)}"}

@app.route('/get_token', methods=['GET'])
def main_api():
    uid = request.args.get('uid')
    password = request.args.get('password')

    # Your Mandatory Credits
    response_data = {
        "credit": "@narutocodexofc",
        "developer": "@narutocodex8"
    }

    # Check if user provided the required info
    if not uid or not password:
        response_data.update({
            "status": "error",
            "message": "Please provide ?uid= and ?password= in the URL"
        })
        return jsonify(response_data), 400

    # Execute login and merge results
    result = get_ff_jwt(uid, password)
    response_data.update(result)
    
    return jsonify(response_data)

# Flask helper for local testing
if __name__ == "__main__":
    app.run(debug=True)
    