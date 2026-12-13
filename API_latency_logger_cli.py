API_lists = []
API_count = int(input("How many API you want to compare? "))
if API_count <= 0:
    raise ValueError("API can't be less than 1")
else:

    for count in range(1,API_count+1):
        API = input(f"Enter {count} API: ")
        if len(API) <= 0:
            raise ValueError("Enter a valid API")
        else:
            API_lists.append(input(API))
        

print(API_lists)

