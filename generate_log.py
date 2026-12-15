from datetime import datetime


def generate_log(data):
    """Write a list of log entries to a file named log_YYYYMMDD.txt.

    Returns the filename so callers (and tests) can find the file.
    Raises ValueError if data is not a list.
    """
    # Validate input: only lists are accepted
    if not isinstance(data, list):
        raise ValueError("Input must be a list of log entries.")

    # Build the filename from today's date, e.g. log_20261215.txt
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Write one entry per line (an empty list creates an empty file)
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # Confirm what was written
    print(f"Log written to {filename}")
    return filename


def fetch_data():
    """Fetch a sample post from a public API; return {} if the request fails."""
    # Imported here so generate_log() still works where requests isn't installed
    import requests

    try:
        response = requests.get(
            "https://jsonplaceholder.typicode.com/posts/1", timeout=10
        )
    except requests.RequestException:
        return {}
    if response.status_code == 200:
        return response.json()
    return {}


if __name__ == "__main__":
    sample_logs = ["User logged in", "User updated profile", "Report exported"]
    generate_log(sample_logs)

    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))