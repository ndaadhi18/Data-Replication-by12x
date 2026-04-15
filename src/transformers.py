import pandas as pd

def split_alnum(text):
    text_part = ""
    numeric_part = ""
    for i in text:
        if i.isdigit():
            numeric_part += i
        else:
            text_part += i

    return (text_part, numeric_part)


def transform_id(id_value, offset):
    prefix, num_part = split_alnum(id_value)
    pad_length = len(num_part)
    num = int(num_part)
    new_num = num + offset
    new_num_str = str(new_num).zfill(pad_length)
    new_id = prefix + new_num_str

    return new_id

