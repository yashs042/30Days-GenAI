def create_profile(name, branch):
    profile = {
        "name": name,
        "branch": branch
    }
    return profile


def display_profile(profile):
    print("===== Developer Profile =====\n")
    print(f"Name: {profile['name']}")
    print(f"Branch: {profile['branch']}")
    print(f"Skills: {', '.join(profile['skills'])}")