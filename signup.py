
def signup(username: str, password: str) -> str:
    if not username or not username.strip():
        return "Error: Username is required."
    if not password or len(password) < 6:
        return "Error: Password must be at least 6 characters long."
    return f"Signup successful for user '{username.strip()}'."

if __name__ == "__main__":
    print(signup("", "secret123"))
    print(signup("karthik", "12345"))
    print(signup("karthik", "secure123"))
