import json
import os

checkpoint = set()

# {
#     "filename": "survey.csv",
#     "last_successful_batch": 4,
#     "status": "in_progress",
# }


def save_checkpoint(checkpoint):
    with open(r"Python\05_json_csv\checkpoint.json", "w") as file:
        json.dump(checkpoint, file, indent=4)


def save_checkpoint_tmp(checkpoint):
    with open(r"Python\05_json_csv\checkpoint.tmp", "w") as file:
        json.dump(checkpoint, file, indent=4)

    os.replace(
        r"Python\05_json_csv\checkpoint.tmp", r"Python\05_json_csv\checkpoint.json"
    )


save_checkpoint_tmp(checkpoint)


def load_checkpoint():
    try:
        with open(r"Python\05_json_csv\checkpoint.json", "r") as file:
            saved_checkpoint = json.load(file)
            return saved_checkpoint
    except FileNotFoundError:
        return None


# saved_checkpoint = load_checkpoint()

# if saved_checkpoint is None:
#     print("No previous checkpoint. Starting a new run.")
# else:
#     print("Resuming from previous checkpoint.")
