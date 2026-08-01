from app import check_user_access
def test_age_less_then_18():
    assert check_user_access(17, False) == "Denied"

def test_user_full_access():
    assert check_user_access(18, True) == "Full Access"

def test_user_access():
    assert check_user_access(18, False) == "User Access"



