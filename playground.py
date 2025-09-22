import pandas as pd
import numpy as np
import utility_io as util
import os
from pathlib import Path
from pre_processing import InconsistentFileFixer


os.chdir("Sample A")
fixer = InconsistentFileFixer(cwd = os.getcwd())
path = Path("C15_bipolar_20V_5Hz.txt")

