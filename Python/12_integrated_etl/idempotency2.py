def process_record(existing_records, incoming_record):

    incoming_record_key = (
        incoming_record["respondent_id"],
        incoming_record["wave_id"],
        incoming_record["question_id"],
    )

    existing_record = existing_records.get(incoming_record_key)

    if existing_record is None:
        existing_records[incoming_record_key] = incoming_record["answer"]
        return "INSERT"

    if existing_records[incoming_record_key] == incoming_record["answer"]:
        return "SKIP"
    else:
        existing_records[incoming_record_key] = incoming_record["answer"]
        return "UPDATE"


def process_records(existing_records, incoming_records):
    seen_keys = set()
    inserted_count = 0
    updated_count = 0
    skipped_count = 0
    processed_records_count = 0
    quarantined_records = []

    for incoming_record in incoming_records:
        incoming_record_key = (
            incoming_record["respondent_id"],
            incoming_record["wave_id"],
            incoming_record["question_id"],
        )

        if incoming_record_key not in seen_keys:
            seen_keys.add(incoming_record_key)
        else:
            quarantined_records.append(incoming_record)
            continue

        result = process_record(existing_records, incoming_record)
        processed_records_count += 1

        if result == "INSERT":
            inserted_count += 1
        elif result == "UPDATE":
            updated_count += 1
        elif result == "SKIP":
            skipped_count += 1
        else:
            raise ValueError(f"Unexpected result: {result}")

    return {
        "inserted_count": inserted_count,
        "updated_count": updated_count,
        "skipped_count": skipped_count,
        "processed_record_count": processed_records_count,
        "quarantined_records": quarantined_records,
    }


existing_records = {(101, 1, 10): "Yes", (102, 1, 10): "No"}

incoming_records = [
    {"respondent_id": 103, "wave_id": 1, "question_id": 10, "answer": "Yes"},
    {"respondent_id": 104, "wave_id": 1, "question_id": 10, "answer": "No"},
    {"respondent_id": 103, "wave_id": 1, "question_id": 10, "answer": "No"},
    {"respondent_id": 101, "wave_id": 1, "question_id": 10, "answer": "Yes"},
    {"respondent_id": 104, "wave_id": 1, "question_id": 10, "answer": "Yes"},
]


result = process_records(existing_records, incoming_records)

print(result)
print(existing_records)
