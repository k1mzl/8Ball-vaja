from flask import Flask, render_template , request
import random
#pip install flask
app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("index.html")

@app.route("/8ball",methods=["POST"])
def ball():

        
        d= request.form

        vprašanje = d.get("vprašanje")

        if "ljubezen" in vprašanje:
            return "Kupi raje GPU"
        else:
            odgovori=["Da", "Ne", "Mogoče", "Vprašaj kasneje"]
            return random.choice(odgovori)
    

        
        

app.run(debug = True)


