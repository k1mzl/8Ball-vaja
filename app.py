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
            rez = "Kupi raje GPU"
            return render_template("index.html",rezultat=rez)
        elif "vikend" in vprašanje:
            rez = "TikTok all day"
            return render_template("index.html",rezultat=rez)
        elif "denar" in vprašanje:
            rez = "Burek only."
            return render_template("index.html",rezultat=rez)
        elif "profesor" in vprašanje:
            rez ="F speedrun"
            return render_template("index.html",rezultat=rez)
        elif vprašanje[-1] == "!":
            rez ="Ne kriči"
            return render_template("index.html",rezultat=rez)

        else:
            odgovori=["Da", "Ne", "Mogoče", "Vprašaj kasneje"]
            rez =random.choice(odgovori)
            return render_template("index.html",rezultat=rez)
    

        
        

app.run(debug = True)


