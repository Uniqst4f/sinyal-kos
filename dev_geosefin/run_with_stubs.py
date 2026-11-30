import os
import runpy
import sys

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, AKAR)

from dev_geosefin.stubs import pasang_stub, tulis_csv_dummy

pasang_stub()
path_dummy = os.path.join(AKAR, "dev_geosefin", "data_dummy.csv")
if not os.path.exists(path_dummy):
    tulis_csv_dummy(path_dummy)
os.environ["SINYALKOS_DATA"] = path_dummy
runpy.run_path(os.path.join(AKAR, "app.py"), run_name="__main__")
