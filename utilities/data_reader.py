import json


def read_json_data(file_path:str):

    data = []
    try:
        file = open(file_path,"r")
        json_data = json.load(file)
        for record in json_data:
            data.append(tuple(record.values()))
    except Exception as e:
        print(f"Error reading json data: {e}")

    return data


