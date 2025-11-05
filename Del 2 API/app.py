import yaml
from apiflask import APIFlask
from apiflask.fields import String, Integer
from apiflask.schemas import Schema

app = APIFlask(__name__)

class PatientIn(Schema):
    first_name = String(required=True)
    last_name = String(required=True)
    age = Integer(required=True)
    bloodtype = String(required=True)
    allergies = String(required=False)

def read_yaml():
    with open("patients.yml") as yaml_file:
        yaml_data = yaml.safe_load(yaml_file)
        return yaml_data


def write_yaml(data):
    with open("patients.yml", "w") as y:
        yaml.dump(data, y)
        """
        adds new patient to yaml file
        """


@app.post("/add_patient")
@app.input(PatientIn)
def add_new_patient(json_data):
    print(json_data)
    data = read_yaml()
    new = data.get("patients").get("id")
    new.setdefault(len(new) + 1, json_data)
    write_yaml(data)
    return {'message': 'Patient added successfully'}, 201

@app.get("/health_data")
def get_health_data():
    """get all data from patients
    """
    data = read_yaml()
    return data