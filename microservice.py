from flask import Flask, request, jsonify
import math
app = Flask(__name__)


@app.route('/', methods=['GET'])
def number():
    number = int(request.args.get('number'))
    if number:
        factorio= str(math.factorial(number))
        result = "even" if number % 2 == 0 else "odd"
        data = {'number': number, 'factorial': factorio, 'result': result}
        return jsonify(data)
    else:
        return 'Give me a number'

if __name__ == '__main__':
    app.run(debug=True)