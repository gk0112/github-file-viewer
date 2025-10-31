import requests

username = "gk0112"  # Replace with your GitHub username

repo = input("📦 Enter repository name: ")
file_path = input("📄 Enter file path (e.g., README.md): ")

url = f"https://raw.githubusercontent.com/{username}/{repo}/main/{file_path}"

response = requests.get(url)
if response.status_code == 200:
    print("\n✅ File Content:\n")
    print(response.text)
else:
    print(f"\n❌ Error {response.status_code}: File not found or repo is private.")
