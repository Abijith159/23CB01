from flask import jsonify
import requests


def log_entry(state,level,package,message):
    body=jsonify({
        "state":f"{state.lower()}",
        "level":f"{level.lower()}",
        "package":f"{package.lower()}",
        "message":f"{message.lower()}",
    })
    response=requests.post("http://4.224.186.213/evaluation-service/logs",body)
    print(response.json())
