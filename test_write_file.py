from functions.write_file import write_file




test = [("lorem.txt", "wait, this isn't lorem ipsum"), ("pkg/morelorem.txt", "lorem ipsum dolor sit amet"), ("/tmp/temp.txt", "this should not be allowed")]
for x in test:
    print(write_file("calculator", *x))
