from flask import Flask,request,json,jsonify
import requests

app=Flask(__name__)

@app.route()
def home():
    api_response=requests.get("http://4.224.186.213/evaluation-service/notifications")
    api_response.json()


if __name__=="__main__":
    app.run()