# Log entry decorator
import datetime
import time
def api_logger(func):
    def wrapper(*args, **kwargs):
        local_data_of_func = {**locals()} #This should always be on top of the functional namespaces if we only want the args to be present
        args_key_names = func.__code__.co_varnames #Tuple of arguments
        
        args_values = local_data_of_func['args']
        args_dict = {}
        
        for i, value in enumerate(args_values):
            args_dict[args_key_names[i]] = value
        args_dict.update(kwargs) #Combining both args and kwargs

        filtered_args = ', '.join(f'{key} = {value}' for key, value in args_dict.items() if key != 'func')

        ct = datetime.datetime.now() #For timestamps
        start = time.time() #For measuring execution time
        result_data = ''
        try:
            print(args, kwargs)
            result = func(*args, **kwargs) #The actual function call
            result_data  += f"{ct} SUCCESS: Returned dict with {len(result)} keys | "
        except ValueError as e:
            result_data += f"{ct} ERROR: ValueError - {e} | "
        except Exception as e:
            print(f'Exception Error: {e}') #We will come here when we fall on exception which we don't have any idea about
        end = time.time()
        exec_time = end - start
        
        result_data += f'Time: {exec_time}s\n'
        log_data = f"{ct} CALL: {func.__name__}({filtered_args})\n{result_data}"
        write_logs(log_data) #writing to file
    return wrapper

def write_logs(data):
    filename = 'api_logs.txt'
    with open(filename, 'a') as f:
        f.writelines(data)
    print(f"Written to {filename} successfully!")
    