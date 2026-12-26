def details(**kargs):
    for key, value in kargs.items():
        print(key, ":", value)
details(name="Dharshi", age=20, dept="AI&DS")