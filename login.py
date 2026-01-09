# LOGIN MODULE - Feature Branch
def authenticate(username, password):
    users = {
        "admin": "admin123",
        "student": "stud123",
        "teacher": "teach456"
    }
    
    if username in users and users[username] == password:
        return True, "Login successful!"
    return False, "Invalid credentials!"

# Test the function
print(authenticate("admin", "admin123"))