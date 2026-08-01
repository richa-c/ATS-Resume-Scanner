import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import config

pd.read_csv(
    config.JOB_PROFILES_CSV
).head()