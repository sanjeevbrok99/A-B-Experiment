from fastapi import FastAPI, HTTPException
from app.repositories.experiment_repo import ExperimentRepository
from app.services.assignment import assign_variant

app = FastAPI()

repo = ExperimentRepository()


@app.get("/experiment")
def get_variant(user_id: str, experiment_name: str = "homepage_test"):

    experiment = repo.get_experiment(experiment_name)

    if not experiment:
        raise HTTPException(status_code=404, detail="Experiment not found")

    variant = assign_variant(user_id, experiment.name, experiment.variants)

    return {
        "user_id": user_id,
        "experiment": experiment_name,
        "variant": variant
    }
