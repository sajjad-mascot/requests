import requests

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

BASE_URL = "https://jsonplaceholder.typicode.com"


# Get all posts
def get_posts():
    response = requests.get(f"{BASE_URL}/posts")
    posts = response.json()

    for post in posts:
        print(post["id"], post["title"])


# Get a single post
def get_post():
    post_id = input("Enter post ID: ")

    response = requests.get(
        f"{BASE_URL}/posts/{post_id}"
    )

    print("Status Code:", response.status_code)
    print(response.json())


# Create a new post
def create_post():
    title = input("Enter title: ")
    body = input("Enter description: ")
    user_id = int(input("Enter user ID: "))

    data = {
        "title": title,
        "body": body,
        "userId": user_id
    }

    response = requests.post(
        f"{BASE_URL}/posts", json=data
    )

    print("Status Code:", response.status_code)
    print(response.json())


# Update a complete post
def update_post():
    post_id = int(input("Enter post ID: "))

    data = {
        "id": post_id,
        "title": input("Enter new title: "),
        "body": input("Enter new description: "),
        "userId": int(input("Enter user ID: "))
    }

    response = requests.put(
        f"{BASE_URL}/posts/{post_id}",
        json=data
    )

    print("Status Code:", response.status_code)
    print(response.json())


# Update only the title
def update_title():
    post_id = input("Enter post ID: ")

    data = {
        "title": input("Enter new title: ")
    }

    response = requests.patch(
        f"{BASE_URL}/posts/{post_id}",
        json=data
    )

    print("Status Code:", response.status_code)
    print(response.json())


# Delete a post
def delete_post():
    post_id = input("Enter post ID: ")

    response = requests.delete(
        f"{BASE_URL}/posts/{post_id}"
    )

    print("Status Code:", response.status_code)

    if response.ok:
        print("Post deletion successful!")
    else:
        print("Failed to delete post.")


# Filter posts by user
def get_user_posts():
    user_id = input("Enter user ID: ")

    response = requests.get(
        f"{BASE_URL}/posts",
        params={"userId": user_id}
    )

    for post in response.json():
        print(post["id"], post["title"])


# Get all users
def get_users():
    response = requests.get(f"{BASE_URL}/users")

    for user in response.json():
        print(user["id"], user["name"], user["email"])


# Get post comments
def get_comments():
    post_id = input("Enter post ID: ")

    response = requests.get(
        f"{BASE_URL}/posts/{post_id}/comments"
    )

    for comment in response.json():
        print(comment["email"], comment["body"])


# Main application
while True:
    print("\n===== POST MANAGEMENT SYSTEM =====")
    print("1. View All Posts")
    print("2. View Single Post")
    print("3. Create New Post")
    print("4. Update Post")
    print("5. Update Post Title")
    print("6. Delete Post")
    print("7. View Posts by User")
    print("8. View All Users")
    print("9. View Post Comments")
    print("0. Exit Application")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            get_posts()
        elif choice == "2":
            get_post()
        elif choice == "3":
            create_post()
        elif choice == "4":
            update_post()
        elif choice == "5":
            update_title()
        elif choice == "6":
            delete_post()
        elif choice == "7":
            get_user_posts()
        elif choice == "8":
            get_users()
        elif choice == "9":
            get_comments()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

    except requests.exceptions.RequestException as error:
        print("API Error:", error)

    except ValueError:
        print("Invalid input!")