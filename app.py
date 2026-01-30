from utils.helper import greet_user

def login(user):
    print(f"{user} logged in successfully.")

def main():
    user_name = "DevOps Learner"
    print("Welcome from MAIN branch")
    print(greet_user(user_name))
    login(user_name)

if __name__ == "__main__":
    main()


