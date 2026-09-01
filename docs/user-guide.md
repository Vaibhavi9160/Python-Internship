# User Guide

## Registration

1. Open the app in the browser.
2. Click Create one on the login page.
3. Enter your name, email, and password.
4. Submit the form.

## Login

1. Use your email and password.
2. A JWT token is stored locally and used to access protected project and task APIs.

## Managing projects

- Create a project with a name and optional description.
- Select a project to view and manage its tasks.
- Delete a project when it is no longer needed.

## Managing tasks

- Add tasks for the selected project.
- Update task status between To do, In progress, and Completed.
- Delete tasks you no longer need.

## Security

- Passwords are never stored in plain text.
- JWT tokens are required to access protected endpoints.
- Unauthorized access to other users' projects or tasks is blocked.
