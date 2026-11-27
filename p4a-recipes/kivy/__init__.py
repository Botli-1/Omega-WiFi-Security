
import importlib.util
from pathlib import Path

import pythonforandroid


core_recipe = (
    Path(pythonforandroid.__file__).parent
    / "recipes"
    / "kivy"
    / "__init__.py"
)

spec = importlib.util.spec_from_file_location(
    "_omega_original_kivy_recipe",
    core_recipe
)

module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class OmegaKivyRecipe(module.KivyRecipe):
    python_depends = []


recipe = OmegaKivyRecipe()
