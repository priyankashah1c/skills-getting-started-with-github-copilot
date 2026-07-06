import copy

from fastapi.testclient import TestClient

from src import app as app_module


client = TestClient(app_module.app)


def setup_function():
    app_module.activities.clear()
    app_module.activities.update(
        copy.deepcopy(
            {
                "Chess Club": {
                    "description": "Learn strategies and compete in chess tournaments",
                    "schedule": "Fridays, 3:30 PM - 5:00 PM",
                    "max_participants": 12,
                    "participants": ["michael@mergington.edu"],
                }
            }
        )
    )


def test_unregister_participant_removes_their_email():
    response = client.post(
        "/activities/Chess Club/signup?email=student@mergington.edu"
    )
    assert response.status_code == 200

    response = client.delete(
        "/activities/Chess Club/signup?email=student@mergington.edu"
    )

    assert response.status_code == 200
    assert "student@mergington.edu" not in app_module.activities["Chess Club"]["participants"]
