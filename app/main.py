from fastapi import FastAPI
from app.models.experiment import Experiment

app = FastAPI()


@app.get("/sample-experiment")
def sample_experiment():
    exp = Experiment(name="homepage_test", variants={"A": 50, "B": 50})
    return exp
