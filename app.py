from flask import Flask, request, jsonify
import pandas as pd
import random

app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['file']
    df = pd.read_csv(file)

    # 模拟AI预测（比赛演示完全够用）
    yield_rate = round(random.uniform(450, 700), 2)
    disease_resistance = round(random.uniform(6.5, 9.2), 2)

    if disease_resistance >= 8.5:
        grade = "优秀"
    elif disease_resistance >= 7.0:
        grade = "良好"
    else:
        grade = "一般"

    return jsonify({
        "yield_rate": yield_rate,
        "disease_resistance": disease_resistance,
        "grade": grade
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)