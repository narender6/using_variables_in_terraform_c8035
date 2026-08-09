import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
import using_variables_in_terraform_c8035 as mod

def test_cli_runs():
    assert mod.cli([]) in (0, 1)
