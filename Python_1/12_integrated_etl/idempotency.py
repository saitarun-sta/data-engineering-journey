# existing_record = {
#     "respondent_id": 101,
#     "wave_id": 1,
#     "question_id": 5,
#     "answer": "Yes",
# }

# incoming_record = {
#     "respondent_id": 101,
#     "wave_id": 1,
#     "question_id": 5,
#     "answer": "Yes",
# }

# existing_records = {
#     "respondent_id": 101,
#     "wave_id": 1,
#     "question_id": 5,
#     "answer": "Yes",
# }

# incoming_record = {"respondent_id": 101, "wave_id": 1, "question_id": 5, "answer": "No"}

from tkinter.messagebox import QUESTION

existing_records = {
    "respondent_id": 101,
    "wave_id": 1,
    "question_id": 5,
    "answer": "Yes",
}

incoming_record = {
    "respondent_id": 101,
    "wave_id": 1,
    "question_id": 6,
    "answer": "Yes",
}


def compare_records(existing_records, incoming_record):
    existing_key = (
        existing_records["respondent_id"],
        existing_records["wave_id"],
        existing_records["question_id"],
    )

    incoming_key = (
        incoming_record["respondent_id"],
        incoming_record["wave_id"],
        incoming_record["question_id"],
    )

    if existing_key != incoming_key:
        return "INSERT"

    if existing_records["answer"] == incoming_record["answer"]:
        return "SKIP"

    if existing_records["answer"] != incoming_record["answer"]:
        return "UPDATE"


print(compare_records(existing_records, incoming_record))

# incoming_record = {
#     "respondent_id": 101,
#     "wave_id": 1,
#     "question_id": 5,
#     "answer": "Yes",
# }

# record_key = (
#     incoming_record["respondent_id"],
#     incoming_record["wave_id"],
#     incoming_record["question_id"],
# )


# existing = existing_records.get(record_key)
