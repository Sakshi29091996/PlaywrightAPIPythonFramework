from utils.validators import validate_status


def test_create_update_delete_post(client):
    # Create
    payload = {"title": "foo", "body": "bar", "userId": 1}
    create_resp = client.post("/posts", payload)
    validate_status(create_resp, 201)
    post_id = create_resp.json()["id"]

    # Update
    update_payload = {"id": post_id, "title": "updated"}
    update_resp = client.put(f"/posts/{post_id}", update_payload)
    validate_status(update_resp, 200)
    assert update_resp.json()["title"] == "updated"

    # Delete
    delete_resp = client.delete(f"/posts/{post_id}")
    validate_status(delete_resp, 200)