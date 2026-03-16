from flask import Flask

app = Flask(__name__)

@app.route('/api/temperatura/<float:grados_c>', methods=['GET'])
def convertir_temperatura(grados_c: float) -> str:
    fahrenheit = (grados_c * 9/5) + 32
    return f"{grados_c} grados Celsius equivalen a {fahrenheit} grados Fahrenheit"

if __name__ == '__main__':

    app.run(debug=True)