from flask import Flask, request, Response
import requests
import json

app = Flask(__name__)

def fetch_data_from_source(query_number):
    try:
        api_url = f"https://adityaapi.onrender.com/api/v1/info?key=Rahul&query={query_number}"
        response = requests.get(api_url, timeout=30)
        
        if response.status_code == 200:
            return response.json()
        else:
            return {"count": 0, "results": []}
            
    except Exception as e:
        print(f"Error: {e}")
        return {"count": 0, "results": []}

@app.route('/api/lookup', methods=['GET'])
def mobile_lookup():
    query_number = request.args.get('query')
    
    if not query_number:
        error_json = {"❌_Error": "Please provide a query number. Example: ?query=1234567890"}
        json_output = json.dumps(error_json, ensure_ascii=False, indent=4)
        return Response(json_output, status=400, content_type='application/json; charset=utf-8')

    raw_data = fetch_data_from_source(query_number)
    
    # SCENARIO 1: AGAR RESULT EMPTY HAI 
    if raw_data.get("count") == 0 or not raw_data.get("results"):
        custom_empty_json = {
            "🔍_Status": "Not Found",
            "📌_Query": query_number,
            "⚠️_Message": "No records found for this number.",
            "💌_BUY_PREMIUM_API_FROM": {
                "🔥_Message": "Buy Premium API with Full Database Here",
                "👑_Developer": "@Aditya_dark0",  # Emoji changed here
                "🛠️_Support": "@Aditya_Elite",
                "📢_Channel": "https://t.me/AdityaXosint"
            }
        }
        json_output = json.dumps(custom_empty_json, ensure_ascii=False, indent=4)
        return Response(json_output, status=200, content_type='application/json; charset=utf-8')
    
    # SCENARIO 2: AGAR DATA MIL JATA HAI
    else:
        filtered_results = []
        
        for index, res in enumerate(raw_data.get("results", []), start=1):
            
            raw_address = res.get("address", "")
            clean_address = raw_address.replace("!", ", ") if raw_address and raw_address != "0" else "N/A"
            
            result_obj = {
                "🪪_Aadhaar": res.get("id","N/A"),# Security aur policy ke according masked
                "👤_Name": res.get("name", "N/A"),
                "👨‍👦_Father": res.get("fname", "N/A"),
                "📱_Mobile": res.get("mobile", "N/A")
            }
            
            if res.get("alt"):
                result_obj["📞_Alternate"] = res.get("alt")
                
            if clean_address != "N/A":
                result_obj["🏠_Address"] = clean_address
                
            if res.get("circle"):
                result_obj["📡_Circle"] = res.get("circle")
                
            filtered_results.append({f"📋_Result_{index}": result_obj})

        success_json = {
            "🔍_Title": "📱 MOBILE LOOKUP RESULT",
            "📌_Number": query_number,
            "📊_Results_Found": raw_data.get("count"),
            "📋_Data": filtered_results,
            "💌_BUY_PREMIUM_API_FROM": {
                "👑_Developer": "@Aditya_dark0",  # Emoji changed here
                "🛠️_Support": "@Aditya_Elite",
                "📢_Channel": "https://t.me/AdityaXosint"
            }
        }
        
        json_output = json.dumps(success_json, ensure_ascii=False, indent=4)
        return Response(json_output, status=200, content_type='application/json; charset=utf-8')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)