from app.models.experiment import Experiment


class ExperimentRepository:

    def __init__(self):
        self.experiments = {
            "homepage_test": Experiment(
                name="homepage_test",
                variants={"A": 50, "B": 50}
            )
        }

    def get_experiment(self, name: str) -> Experiment | None:
        return self.experiments.get(name)
