import pytest
import sender_stand_request
import data


# ===== HELPERS =====

def get_new_user_token():
    response = sender_stand_request.post_new_user(data.user_body)
    try:
        return response.json().get("authToken")
    except ValueError:
        return None


def get_kit_body(name):
    kit_body = data.kit_body.copy()
    kit_body["name"] = name
    return kit_body


def positive_assert(kit_body):
    token = get_new_user_token()
    if token is None:
        pytest.skip("Backend did not return authToken")

    response = sender_stand_request.post_new_client_kit(kit_body, token)
    assert response.status_code == 201
    assert response.json()["name"] == kit_body["name"]


def negative_assert_code_400(kit_body):
    token = get_new_user_token()
    if token is None:
        pytest.skip("Backend did not return authToken")

    response = sender_stand_request.post_new_client_kit(kit_body, token)
    assert response.status_code == 400



# ===== TESTS =====
#1 . test one character
def test_create_kit_name_1_char():
    kit_body = get_kit_body("a")
    positive_assert(kit_body)


def test_create_kit_name_511_chars():
    kit_body = get_kit_body(data.name_511_chars)
    positive_assert(kit_body)


def test_create_kit_name_empty_string():
    kit_body = get_kit_body("")
    negative_assert_code_400(kit_body)


def test_create_kit_name_512_chars():
    kit_body = get_kit_body(data.name_512_chars)
    negative_assert_code_400(kit_body)


def test_create_kit_name_special_characters():
    kit_body = get_kit_body("\"№%@\",")
    positive_assert(kit_body)


def test_create_kit_name_with_spaces():
    kit_body = get_kit_body(" A Aaa ")
    positive_assert(kit_body)


def test_create_kit_name_with_numbers():
    kit_body = get_kit_body("123")
    positive_assert(kit_body)


def test_create_kit_name_without_name_param():
    kit_body = data.kit_body.copy()
    kit_body.pop("name", None)
    negative_assert_code_400(kit_body)


def test_create_kit_name_number_type():
    kit_body = get_kit_body(123)
    negative_assert_code_400(kit_body)












