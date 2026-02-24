# Importing flask to our application
from flask import *

#Initializing the flask app
app = Flask(__name__)

# define a simple route/endpoint
# This route corresponds to a web application  function
@app.route("/api/home")
# This is the function that runs when the route is accessed
def home():
    return jsonify({"Message":"Welcome to home api"})


#define a simple route
@app.route("/api/products") 
# function that corresponding to the route
def products():
    return jsonify({"Message":"Welcome to products api"})

# define a simple route
@app.route("/api/services")
# function that responding to the route
def services():
    return jsonify({"Message":"Welcome to services api"})



# runs the app when this file is executed
app.run(debug=True)