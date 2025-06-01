import pytest


@pytest.fixture
def check_dict_in_list_has_attribute():
    def _check_dict_in_list_has_attribute(dict_list, key, values):
        return all(d.get(key) in values for d in dict_list)

    return _check_dict_in_list_has_attribute
