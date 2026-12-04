from flask import Flask, render_template

app = Flask(__name__)

@app.route("/produtos")
def produtos():
    catalogo =[

        {"nome": "teclado mecãnico", "preco": 250.00, "disponivel":True}
        {"nome": "Mouse gamer","preco": 120.50, "disponivel":True},
        {"nome": "Monitor 24/","preco": 890.00, "disponivel": True},
        {"nome": "headset USB", "preco":180.00, "disponivel": False}

    ]
    return render_template("produtos.html", catalogo=catalogo)

if __name__ == "__main__":
    app.run(debug=True)
