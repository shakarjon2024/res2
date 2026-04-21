from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=["GET","POST"])
def result():
    res = []

    if request.method == "POST":
        kitob_nomi = request.form.get("kitob_nomi")
        muallif = request.form.get("muallif")
        sahifalar = request.form.get("sahifalar")

        if len(kitob_nomi) > 3 and len(muallif) > 3 and  int(sahifalar) >= 50:
            res = [kitob_nomi, muallif, sahifalar]
        else:
            res = ["Malumotlar notogri kiritildi"]
            

        return render_template("result.html", res=res)
    
    return render_template("index.html")




if __name__ == '__main__':
    app.run(debug=True)
