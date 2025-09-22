import numpy as np
from pathlib import Path
import glob
from typing import Iterable, Dict
import os
import pandas as pd
from typing import TypedDict, NotRequired, Unpack



class PandasKwargs(TypedDict):
    header: int
    skipfooter: int
    sep: NotRequired[str]
    encoding: NotRequired[str]
    engine: NotRequired[str]



def list_files(folder: str | Path,
               pattern: str = "*.txt") -> list[Path]:
    return list(Path(folder).glob(pattern))



def load_txt_files(paths: Iterable[Path|str], 
               **pd_read_csv_kwargs: Unpack[PandasKwargs]) -> Dict[str, pd.DataFrame]:
    out = {}
    for path in paths:
        out[path.stem] = pd.read_csv(path, **pd_read_csv_kwargs)
    return out


