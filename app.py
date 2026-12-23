
from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>User Registration</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background: #eaf0ff;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            margin: 0;
        }

        .container {
            background: white;
            padding: 30px;
            width: 320px;
            border-radius: 12px;
            box-shadow: 0 4px 15px #0002;
        }

        h2 {
            text-align: center;
            color: #243b75;
        }

        label {
            display: block;
            margin-top: 15px;
        }

        input {
            width: 100%;
            padding: 10px;
            margin-top: 6px;
            box-sizing: border-box;
            border: 1px solid #ccc;
            border-radius: 6px;
        }

        button {
            width: 100%;
            padding: 12px;
            margin-top: 20px;
            background: #243b75;
            color: white;
            border: none;
            border-radius: 6px;
            cursor: pointer;
        }

        .result {
            margin-top: 20px;
            padding: 12px;
            background: #e2f8e8;
            border-radius: 6px;
        }
    </style>
</head>

<body>

<div class="container">

    <h2>User Registration</h2>

    <form method="POST">

        <label>Name</label>
        <input type="text" name="name"
               placeholder="Enter your name" required>

        <label>Email ID</label>
        <input type="email" name="email"
               placeholder="Enter your email" required>

        <button type="submit">Submit</button>

    </form>

    {% if name and email %}
    <div class="result">
        <h3>Registration Successful!</h3>
        <p><b>Name:</b> {{ name }}</p>
        <p><b>Email:</b> {{ email }}</p>
    </div>
    {% endif %}

</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():

    name = ""
    email = ""

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()

        if not name or not email:
            return "Please enter both name and email."

    return render_template_string(
        HTML,
        name=name,
        email=email
    )


if __name__ == "__main__":
    app.run(debug=True)
