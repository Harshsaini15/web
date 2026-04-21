from rapidfuzz import process

def match_list(user_list, valid_list):
    result = []
    for item in user_list:
        match = process.extractOne(item, valid_list)
        if match:
            result.append(match[0])
    return result