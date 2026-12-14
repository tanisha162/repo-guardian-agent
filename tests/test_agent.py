import pytest
from guardian_workspace.manager import validate_workspace
def test_invalid_workspace():
    with pytest.raises(FileNotFoundError):
        validate_workspace("non_existent_xyz")
