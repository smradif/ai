from collections import defaultdict, OrderedDict

# Default dict initialised with default values
default_dict: defaultdict[str, int] = defaultdict(int)

default_dict['a'] += 1
default_dict['b'] += 2

print("Default dictionary:", default_dict)


ordered_dict: OrderedDict[str, int] = OrderedDict()
ordered_dict['a'] = 1
ordered_dict['b'] = 2
ordered_dict['c'] = 3

print("Ordered dictionary: ", ordered_dict)




