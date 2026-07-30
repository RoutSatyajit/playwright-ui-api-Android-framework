import json
from pathlib import Path


class JsonHelper:

    @staticmethod
    def read_json(file_path):
        """
        Read JSON file and return dictionary
        """
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    @staticmethod
    def write_json(file_path, data):
        """
        Write dictionary to JSON file
        """
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

    @staticmethod
    def update_json(file_path, key, value):
        """
        Update a key in JSON file
        """
        data = JsonHelper.read_json(file_path)

        data[key] = value

        JsonHelper.write_json(
            file_path,
            data
        )

    @staticmethod
    def get_value(data, key):
        """
        Get value from dictionary safely
        """
        return data.get(key)

    @staticmethod
    def pretty_print(data):
        """
        Pretty print JSON
        """
        print(
            json.dumps(
                data,
                indent=4,
                ensure_ascii=False
            )
        )

    @staticmethod
    def save_response(response, file_path):
        """
        Save API response to JSON file
        """
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(
                response.json(),
                file,
                indent=4,
                ensure_ascii=False
            )

    @staticmethod
    def file_exists(file_path):
        """
        Check if JSON file exists
        """
        return Path(file_path).exists()