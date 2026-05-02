from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = [float(x) for x in request.form.values()]
    prediction = model.predict([data])

    result = "CKD Detected" if prediction[0] == 1 else "No CKD"

    return render_template('index.html', prediction_text=result)

if __name__ == "__main__":
    app.run(debug=True)