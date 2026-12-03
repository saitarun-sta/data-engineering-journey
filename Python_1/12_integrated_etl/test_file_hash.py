from calculate_hash import calculate_file_hash
from pathlib import Path
import tempfile


def test_file_hash():

    # Create a temporary directory
    with tempfile.TemporaryDirectory() as temp_dir:

        # Create file paths using pathlib
        temp_dir = Path(temp_dir)

        file_path = temp_dir / "test.txt"
        empty_file_path = temp_dir / "empty.txt"

        # Test 1: Create a file containing Hello
        file_path.write_text("Hello")

        print("Test 1: File created successfully")

        # Test 2: Calculate hash twice
        hash1 = calculate_file_hash(file_path)
        hash2 = calculate_file_hash(file_path)

        print("Test 2: Hash values match:", hash1 == hash2)

        # Test 3: Change content to Hello World
        file_path.write_text("Hello World")

        hash3 = calculate_file_hash(file_path)

        print("Test 3: Hash changed after modification:", hash1 != hash3)

        # Test 4: Create an empty file
        empty_file_path.write_text("")

        print("Test 4: Empty file created:", empty_file_path.exists())

        # Test 5: Calculate empty file hash
        empty_file_hash = calculate_file_hash(empty_file_path)

        print("Test 5: Empty file hash:", empty_file_hash)


test_file_hash()
