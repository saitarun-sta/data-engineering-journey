import json


def validate_age(age):
    if isinstance(age, bool) or not isinstance(age, int):
        return None, "Age must be an integer"

    if not 0 <= age <= 120:
        return None, "Invalid age"

    return age, None


def validate_country(country):

    if country is None:
        return (None, "Country cannot be null")

    if not isinstance(country, str):
        return (None, "Country must be a string")

    country = country.strip()

    if country == "":
        return (None, "Country cannot be empty")

    return country, None


def process_record(record):
    try:
        customer = json.loads(record)
    except json.JSONDecodeError:
        return {
            "status": "invalid",
            "record": None,
            "errors": ["Parsing error"],
            "warnings": [],
        }
    except TypeError:
        return {
            "status": "invalid",
            "record": None,
            "errors": ["Invalid input type"],
            "warnings": [],
        }

    if not isinstance(customer, dict):
        return {
            "status": "invalid",
            "record": None,
            "errors": ["Invalid record type"],
            "warnings": [],
        }

    customer = customer.copy()

    if "schema_version" not in customer:
        return {
            "status": "invalid",
            "record": None,
            "errors": ["Missing schema_version"],
            "warnings": [],
        }

    errors = []
    warnings = []

    validate_schema, schema_error = validate_schema_version(customer["schema_version"])

    if validate_schema is not None:
        customer["schema_version"] = validate_schema
    else:
        return {
            "status": "invalid",
            "record": None,
            "errors": [schema_error],
            "warnings": [],
        }

    if validate_schema == 1:
        allowed_keys = {"country", "age", "schema_version"}

    elif validate_schema == 2:
        allowed_keys = {"country", "age", "city", "schema_version"}

    unexpected_keys = set(customer.keys()) - allowed_keys

    if unexpected_keys:
        warnings.append(f"Unexpected Keys: {list(sorted(unexpected_keys))}")

    if "country" not in customer:
        errors.append("Missing country")
    else:
        country_details, country_error = validate_country(customer["country"])
        if country_details is None:
            errors.append(country_error)
        else:
            customer["country"] = country_details

    if validate_schema == 2:
        if "city" not in customer:
            errors.append("Missing city")
        else:
            city, city_error = validate_city(customer["city"])
            if city is not None:
                customer["city"] = city
            else:
                errors.append(city_error)

    if "age" not in customer:
        errors.append("Missing age")
    else:
        age_value = customer["age"]
        age, age_error = validate_age(age_value)
        if age is None:
            errors.append(age_error)
        else:
            customer["age"] = age

    if errors:
        return {
            "status": "invalid",
            "record": customer,
            "errors": errors,
            "warnings": warnings,
        }

    return {
        "status": "valid",
        "record": customer,
        "errors": [],
        "warnings": warnings,
    }


def validate_city(city):

    if city is None:
        return None, "City cannot be null"

    if not isinstance(city, str):
        return None, "City must be a string"

    cleaned_city = city.strip()

    if cleaned_city == "":
        return None, "City cannot be empty"

    return cleaned_city, None


# seta = {1, 2, 3}
# setb = {
#     1,
#     2,
# }

# if you want to check if there should not be no new things in the adding records then that record need to be put first
# setc = setb - seta
# print(setc)


def validate_schema_version(version):

    if not isinstance(version, int) or isinstance(version, bool):
        return None, "Version should be integer"

    if version not in (1, 2):
        return None, "Only version 1 and 2 are supported"

    return version, None


def process_batch(records):
    valid_records = []
    invalid_records = []

    for record in records:
        result = process_record(record)

        if result["status"] == "invalid":
            invalid_records.append(result)

        else:
            # Your code here
            valid_records.append(result)

    return {"valid_records": valid_records, "invalid_records": invalid_records}


def create_batches(records, batch_size):
    batches = []

    if not isinstance(records, list):
        return None, "Records should be a list type"

    validated_size, error_message = validate_batchsize(batch_size)

    if validated_size is None:
        return None, error_message

    if records == []:
        return [], None

    for start in range(0, len(records), validated_size):
        batch = records[start : start + validated_size]
        batches.append(batch)
    return batches, None


def validate_batchsize(batch_size):
    if batch_size is None:
        return (None, "Batchsize should not be None")

    if not isinstance(batch_size, int) or isinstance(batch_size, bool):
        return (None, "Batchsize should not be boolen and should be integer")

    if batch_size <= 0:
        return (None, "Batchsize should not be negative or 0")

    return (batch_size, None)


def process_dataset(records, batch_size):
    all_valid_records = []
    all_invalid_records = []

    batches, error_message = create_batches(records, batch_size)

    if batches is None:
        return {
            "status": "failed",
            "valid_records": [],
            "invalid_records": [],
            "error": error_message,
        }
    else:
        for batch in batches:
            result = process_batch(batch)
            all_valid_records.extend(result["valid_records"])
            all_invalid_records.extend(result["invalid_records"])

        return {
            "status": "success",
            "valid_records": all_valid_records,
            "invalid_records": all_invalid_records,
            "error": None,
        }


