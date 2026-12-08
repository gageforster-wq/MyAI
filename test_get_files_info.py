from functions.get_files_info import get_files_info


tests = ['.', 'pkg', '/bin', '../']
for x in tests:
    print(f'Result for {x} directory:')
    print(f'{get_files_info("calculator", x)}')


