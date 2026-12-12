from src.inputs import read
from src.checks import validate
import pandas as pd, pytest


@pytest.mark.parametrize("ext", ["xlsx", "csv"])
def test_mapping(tmp_path, ext):
    f = pd.DataFrame({"source": [1], "extra": [2]})
    path = tmp_path / ("sheet." + ext)
    getattr(f, "to_excel" if ext == "xlsx" else "to_csv")(path, index=False)
    assert list(read(path, {"source": "id"})) == ["id"]
    with pytest.raises(KeyError):
        read(path, {"missing": "x"})


def test_keys():
    with pytest.raises(ValueError):
        validate({"orders": pd.DataFrame({"id": [1, 1]})})


def test_bad_timestamp():
    with pytest.raises(ValueError):
        validate({"orders": pd.DataFrame({"id": [1], "approved": ["2020-02-31"]})})
