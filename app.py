from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# Temporary in-memory database
evacuation_zones = [
    {
        "id": 1,
        "location": "Block A",
        "people": 120,
        "priority": "High",
        "route": "Exit Gate 1"
    },
    {
        "id": 2,
        "location": "Library",
        "people": 60,
        "priority": "Medium",
        "route": "Exit Gate 2"
    }
]


HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Evacuation Planner</title>
<style>
body {
    font-family: Arial;
    background:#f4f6f8;
    padding:30px;
}

.container {
    background:white;
    padding:20px;
    border-radius:10px;
}

.card {
    padding:15px;
    margin:10px;
    background:#e8f0fe;
    border-radius:8px;
}

.high {
    background:#ffcccc;
}

.medium {
    background:#fff3cd;
}

.low {
    background:#d4edda;
}

input,button {
    padding:8px;
    margin:5px;
}

button {
    background:#0066cc;
    color:white;
    border:none;
}
</style>
</head>

<body>

<div class="container">

<h1>🚨 Evacuation Planning System</h1>

<form action="/add" method="post">

<input name="location" placeholder="Location" required>
<input name="people" placeholder="People Count" required>

<select name="priority">
<option>High</option>
<option>Medium</option>
<option>Low</option>
</select>

<input name="route" placeholder="Emergency Route" required>

<button>Add Plan</button>

</form>


<h2>Evacuation Zones</h2>

{% for zone in zones %}

<div class="card {{zone.priority.lower()}}">

<h3>{{zone.location}}</h3>

<p>
People: {{zone.people}}
<br>
Priority: {{zone.priority}}
<br>
Route: {{zone.route}}
</p>

</div>

{% endfor %}

</div>

</body>
</html>

"""


@app.route("/")
def home():

    return render_template_string(
        HTML,
        zones=evacuation_zones
    )


@app.route("/add", methods=["POST"])
def add_plan():

    new_plan = {

        "id": len(evacuation_zones)+1,

        "location":
        request.form["location"],

        "people":
        request.form["people"],

        "priority":
        request.form["priority"],

        "route":
        request.form["route"]

    }

    evacuation_zones.append(new_plan)

    return """
    <h2>Plan Added Successfully</h2>
    <a href="/">Go Back</a>
    """


@app.route("/api/plans")
def api():

    return jsonify(evacuation_zones)



if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )