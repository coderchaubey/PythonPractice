import csv

def read_logs(filename):
    """
    Generator that yields parsed log entries as dicts.
    Each dict should have: timestamp, level, message
    Memory-efficient: don't load entire file.
    """
    with open(filename, mode='r') as file:
        dic = csv.DictReader(file)
        for line in dic:
            yield line

for logs in read_logs('test_logs.csv'):
    print(logs)


filtered_list = []

def filter_by_level(logs, level):
    """
    Generator that filters logs by level (ERROR, INFO, WARNING).
    Takes a generator as input, yields filtered results.
    """
    filtered_list
    if level == logs['level']:
        filtered_list.append(logs)

for logs in read_logs('test_logs.csv'):
    filter_by_level(logs, 'ERROR')
print(filtered_list)


from collections import Counter
counter_list = []
def count_by_level(logs):
    """
    Returns a Counter with counts for each log level.
    Example: Counter({'INFO': 150, 'ERROR': 23, 'WARNING': 12})
    """
    
    counter_list.append(logs['level'])
    
for logs in read_logs('test_logs.csv'):
    count_by_level(logs)
    
c = Counter(counter_list)
print(c)


def find_patterns(logs, keyword):
    """
    Generator that yields logs containing the keyword (case-insensitive).
    """
    for k, v in logs.items():
        if keyword in k or keyword in v:
            return logs
            
keyword_lists = []
for logs in read_logs('test_logs.csv'):
    log = find_patterns(logs, '10:23:45')
    if log:
        keyword_lists.append(log)
print(keyword_lists)



def get_error_summary(filename):
    """
    Returns a dict with error analysis:
    {
        'total_errors': int,
        'unique_error_messages': set,
        'first_error_time': str,
        'last_error_time': str
    }
    Use generators for memory efficiency.
    """
    error_dict = {
        'total_errors': 0,
        'unique_error_messages': {},
        'first_error_time': '',
        'last_error_time': ''
    }
    with open(filename, mode='r') as file:
        dic = csv.DictReader(file)
        total_errors = 0
        unique_error_messages = set()

        for line in dic:

            if 'ERROR' in line['level'] and error_dict['first_error_time'] == '':
                error_dict['first_error_time'] = line['timestamp'].split()[1]
                total_errors += 1
                unique_error_messages.add(line['message'])
            elif 'ERROR' in line['level']:
                error_dict['last_error_time'] = line['timestamp'].split()[1]
                total_errors += 1
                unique_error_messages.add(line['message'])
        error_dict['unique_error_messages'] = unique_error_messages
        error_dict['total_errors'] = total_errors
        return error_dict

summary = get_error_summary('test_logs.csv')
print(summary)