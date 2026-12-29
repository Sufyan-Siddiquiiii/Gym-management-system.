from flask import Flask, render_template

app = Flask(__name__)

GYM_NAME = "Iron House Fitness"


@app.route("/")
def home():
    highlights = [
        {"title": "Strength Training", "image": "training.jpg",
         "text": "Free weights, squat racks and benches for every level."},
        {"title": "Modern Machines", "image": "equipment.jpg",
         "text": "Treadmills and machines for full body workout."},
        {"title": "Free Weights", "image": "weights.jpg",
         "text": "A complete range of dumbbells for all members."},
    ]
    return render_template("home.html", gym=GYM_NAME, highlights=highlights)


@app.route("/about")
def about():
    team = [
        {"name": "Ahmed Raza", "role": "Head Trainer"},
        {"name": "Sana Khan", "role": "Yoga Instructor"},
        {"name": "Bilal Sheikh", "role": "Fitness Coach"},
    ]
    facilities = ["Modern weight training area", "Separate cardio section",
                  "Locker and changing rooms", "Clean drinking water",
                  "Ladies timing (10 AM to 1 PM)"]
    return render_template("about.html", gym=GYM_NAME, team=team,
                           facilities=facilities)


@app.route("/membership")
def membership():
    plans = [
        {"name": "Basic", "price": 2000,
         "features": ["Gym floor access", "Locker facility"]},
        {"name": "Standard", "price": 3500,
         "features": ["Gym floor access", "Locker facility", "Cardio zone",
                      "Diet guidance"]},
        {"name": "Premium", "price": 5000,
         "features": ["All Standard features", "Personal trainer",
                      "Yoga classes"]},
    ]
    services = [("Personal Training", "One to one sessions with a coach"),
                ("Group Classes", "Yoga and aerobics in small batches"),
                ("Diet Plan", "Simple meal guidance for your goal")]
    return render_template("membership.html", gym=GYM_NAME, plans=plans,
                           services=services)


if __name__ == "__main__":
    app.run(debug=True)
