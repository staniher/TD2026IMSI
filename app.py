from flask import Flask, render_template, request
import joblib
app=Flask(__name__)
modelDT = joblib.load("modelDT.pkl")
resultat = None

@app.route("/")
def home():
	return render_template("index.html")
@app.route("/predict", methods = ["POST"])
def predict():
	Gender = int(request.form.get("gender"))
	Age = int(request.form.get("age"))
	Family_background = int(request.form.get("family_background"))
	Relationship_status = int(request.form.get("relationship_status"))
	Marital_status = int(request.form.get("marital_status"))
	Living_style = int(request.form.get("living_style"))
	Current_semester = request.form.get("current_semester")
	CGPA = request.form.get("CGPA")
	friend_circle = int(request.form.get("friend_circle"))
	Health_condition = int(request.form.get("health_condition"))
	Cost_without_study =request.form.get("cost_without_study")
	Home_division = int(request.form.get("home_division"))
	X = [[Gender, Age, Family_background, Relationship_status,Marital_status, Living_style, Current_semester, CGPA,friend_circle, Health_condition, Cost_without_study,Home_division]]
	prediction = modelDT.predict(X)[0]
	if prediction == 0:
		resultat = "Vous n'etes pas depresse"
	elif prediction == 1:
		resultat = "Vous etes depresse"
	return render_template("index.html", prediction = resultat)
if __name__=="__main__":
	app.run(debug = True)