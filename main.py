from utils.helpers import add_numbers, greet
import yaml

def load_config(path="config.yaml"):
    with open(path, "r") as f:
        return yaml.safe_load(f)

if __name__ == "__main__":
    config = load_config()
    print("🚀 Running Test Repository")
    print(f"App Name: {config['app_name']}")
    print(f"Result of 2 + 3 = {add_numbers(2, 3)}")
    greet(config["user"])
