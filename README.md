# Minecraft Reasoning Path Evaluation

## Files
- `model_interface.py`: expected model interface
- `evaluator.py`: evaluation metrics and dataset evaluator
- `dummy_model.py`: simple test model
- `example_dataset.json`: small sample dataset
- `run_example.py`: example runner

## Expected sample format
```json
{
  "biome": "forest",
  "nearby_structure": "village_house",
  "task": "obtain_iron_pickaxe",
  "reasoning_path": ["get_wood", "craft_wooden_pickaxe"]
}
```

## Expected model interface
```python
class Model:
    def eval(self, sample):
        return ["step1", "step2"]
```

## Metrics
- exact match
- step F1
- normalized edit distance
- task validity

## Run example
```bash
python run_example.py
```
