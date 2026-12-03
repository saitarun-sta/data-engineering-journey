# ETL Challenge — Conflict-Aware Processing

"""
Business rules
Normalize name and country using .strip().
Convert age to int.
Business key = (name, country).
First valid record for a business key becomes the current record.
Same business key + same age → duplicate.
Same business key + different age → conflict.
If conflict occurs:
higher-priority source replaces the current record
old record goes into audit_history
lower-priority incoming record goes into conflicts
If incoming source has lower priority, current record stays.
We are assuming all records are valid for this exercise.
Expected structures

"""

# Start with:

# current_records = {}
# duplicates = []
# conflicts = []
# audit_history = []

# Use the business key as the dictionary key.

# At the end, current_records should contain the best currently accepted record for each customer.

# Your task

# Write:


# def process_rows(rows, source_priority): ...


# Don't worry about making it production-perfect yet.

# Important: Try the implementation yourself. If you get stuck, use HINT.

# We have:

rows = [
    {"name": " Rahul ", "age": "25", "country": " India ", "source": "survey"},
    {"name": "Rahul", "age": "25", "country": "India", "source": "crm"},
    {"name": "Rahul", "age": "26", "country": "India", "source": "crm"},
    {"name": "Priya", "age": "30", "country": "India", "source": "survey"},
]

# Source priority:

source_priority = {
    "crm": 1,
    "survey": 2,
}

# Lower number = higher priority.


def validation(rows):
    valid_rows = []
    invalid_rows = []

    for row in rows:
        normalized_row = row.copy()
        normalized_row["name"] = row["name"].strip()
        normalized_row["country"] = row["country"].strip()

        age, age_error = validate_age(row["age"])
        if age is not None:
            normalized_row["age"] = age
        else:
            invalid_row = row.copy()
            invalid_row["error"] = age_error
            invalid_rows.append(invalid_row)
            continue

        valid_rows.append(normalized_row)

    return valid_rows, invalid_rows


def validate_age(age):
    errors = []
    try:
        final_age = int(age)

        if 0 <= final_age <= 120:
            return final_age, None
        else:
            errors.append("invalid_age")
            return None, errors

    except (ValueError, TypeError):
        errors.append("invalid_age")
        return None, errors


current_records = {}
duplicates = []
conflicts = []
audit_history = []


def process_rows(rows, source_priority):

    temp_set = set()

    for row in rows:
        business_key = (row["name"], row["country"])
        if business_key not in current_records:
            current_records[business_key] = row
        else:
            if row["age"] == current_records[business_key]["age"]:
                duplicates.append(row)
            else:
                existing = current_records[business_key]
                if source_priority[row["source"]] < source_priority[existing["source"]]:
                    conflicts.append(row)
                    changing_entry = current_records[business_key].copy()
                    changing_entry["reason"] = "incoming source had higher priority"
                    audit_history.append(changing_entry)
                    current_records[business_key] = row.copy()
                else:
                    conflicts.append(row)


valid_rows, invalid_rows = validation(rows)

process_rows(valid_rows, source_priority)

print("current_records", current_records)
print("duplicate_records", duplicates)
print("conflicts", conflicts)
print("audit_history", audit_history)
