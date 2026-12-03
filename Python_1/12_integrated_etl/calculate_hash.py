import hashlib


def calculate_file_hash(file_path):
    sha_256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(8192):
            sha_256.update(chunk)

    return sha_256.hexdigest()


print(calculate_file_hash(r"Python\12_integrated_etl\respondents.json"))
