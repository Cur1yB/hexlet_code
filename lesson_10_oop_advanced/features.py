from typing import List, Dict, Tuple

example = [('name', 'Stepan'), ('age',), ('city', 'Tomsk')]

def list_to_dict(input_list: List[Tuple[str]], input_dict: Dict) -> Dict[str, str]:
    for i in range(len(input_list)):
        try:
            key = input_list[i][0]
            value = input_list[i][1]
        except IndexError:
            print('Uncorrect format of tuple')
            raise IndexError
        try:
            input_dict[key] = value
        except TypeError:
            print('Uncorrect format of dict')
            raise TypeError
    return input_dict

        
result = {}
print(list_to_dict(example, result))

