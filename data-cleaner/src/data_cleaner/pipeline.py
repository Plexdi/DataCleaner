# read YAML -> build steps -> run -> call IO
from typing import Any
import yaml

from . import io as io_mod
from .steps import STEP_REGISTRY

class Pipeline:
    def __init__(self, config: dict[str, Any]):
        self.config = config

    def _build_steps(self):
        steps = []
        for raw in self.config.get("steps", []):
            if "name" not in raw:
                raise ValueError("Each step needs a 'name' field.")
            raw = raw.copy()
            name = raw.pop("name")
            cls = STEP_REGISTRY.get(name)
            if not cls:
                raise ValueError(f"Unknown step '{name}'. Known: {list(STEP_REGISTRY)}")
            step = cls(**raw) if raw else cls()
            steps.append(step)
        return steps

    def run(self):
        input_path = self.config["input"]
        output_path = self.config["output"]
        load = io_mod.load_CSV
        df = load(input_path)

        for step in self._build_steps():
            df = step.apply(df)

        io_mod.save(df, output_path)
        return {"output": output_path, "rows": len(df)}

def from_yaml(path: str) -> Pipeline:
    with open(path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    return Pipeline(cfg)
