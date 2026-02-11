from pyscript import document

def account_creation(e):
    output = document.getElementById("output")
    output.innerHTML = ""

    username = document.getElementById("username").value.strip()
    password = document.getElementById("password").value

    if len(username) < 7:
        output.innerHTML = f"❌ Username must be at least 7 characters long. Add {7 - len(username)} more character/s."
        return

    if len(password) < 10:
        output.innerHTML = f"❌ Password must be at least 10 characters long. Add {10 - len(password)} more character/s."
        return

    has_letter = False
    has_number = False

    for char in password:
        if char.isalpha():
            has_letter = True
        if char.isdigit():
            has_number = True

    if not has_letter:
        output.innerHTML = "❌ Password must contain at least one letter."
        return

    if not has_number:
        output.innerHTML = "❌ Password must contain at least one number."
        return

    output.innerHTML = "✅ Account successfully created! You may now log in."
