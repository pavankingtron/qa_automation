# Login test data
login_test_data = [
    ("student", "Password123", "success"),
    ("student", "wrongpass", "Your password is invalid!"),
    ("wronguser", "Password123", "Your username is invalid!"),
    ("", "Password123", "Your username is invalid!"),
    ("student", "", "Your password is invalid!")
]

forgot_password_data = [
    ("", "Email is required"),
    ("unknown@test.com", "Email not registered"),
    ("admin@test.com", "Password reset link sent")
]

