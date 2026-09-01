"""Validation error tests."""


def test_registration_requires_valid_email(client):
    response = client.post('/auth/register', json={
        'name': 'Test User',
        'email': 'not-an-email',
        'password': 'password123'
    })
    assert response.status_code == 422


def test_project_name_cannot_be_empty(client, test_user_token):
    token, _ = test_user_token
    headers = {'Authorization': f'Bearer {token}'}
    response = client.post('/projects/', json={'name': '', 'description': 'desc'}, headers=headers)
    assert response.status_code == 422
