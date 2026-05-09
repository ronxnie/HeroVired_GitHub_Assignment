import Flask

app = Flask(__name__)
print ('New Python file')
print ('New file for GitHub Project')

# Adding a new functionality to the code

def greet(name):
    return f"Hello, {name}!"

# Calling the greet function
print(greet("Aditya"))

print ('Adding a new line to the code')
# Adding a new line to the code

def farewell(name):
    return f"Goodbye, {name}!"

# Calling the farewell function
print(farewell("Aditya"))

# Adding a new line to the code
print ('Added new routes for greet and farewell functions routes')


@app.route('/greet/<name>')
def greet_route(name):
    return greet(name) 

@app.route('/farewell/<name>')
def farewell_route(name):
    return farewell(name)

@app.route('/')
print ('Incorrect route definition, should be a function definition')
