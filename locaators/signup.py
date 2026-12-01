class signup:
    button_login = ("link","Signup / Login") #page.get_by_role("link", name="Signup / Login", exact=True)
    field_nama = ("signup-name", True) #page.get_by_test_id("signup-name")
    field_email = ("signup-email", True) #page.get_by_test_id("signup-email")
    button_signup = ("signup-button", "Signup") #page.get_by_test_id("signup-button")