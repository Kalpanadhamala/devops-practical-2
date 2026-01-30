from utils.helper import greet_user

def logout(user):
    print(f"{user} logged out successfully.")

def main():
    user_name = "DevOps Learner"
    print(greet_user(user_name))
    logout(user_name)

if __name__ == "__main__":
    main()

