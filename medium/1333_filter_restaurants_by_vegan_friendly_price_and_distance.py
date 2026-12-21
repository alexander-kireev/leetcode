def filterRestaurants(
    restaurants: list[list[int]],
    veganFriendly: int,
    maxPrice: int,
    maxDistance: int
) -> list[int]:
    ID = 0
    RATING = 1
    VEGAN = 2
    PRICE = 3
    DISTANCE = 4

    filtered_restaurants = []

    for r in restaurants:
        if veganFriendly and not r[VEGAN]:
            continue

        if r[PRICE] > maxPrice:
            continue

        if r[DISTANCE] > maxDistance:
            continue

        filtered_restaurants.append(r)
    
    
    filtered_restaurants.sort(key=lambda x: (-x[RATING], -x[ID]))

    output = []

    for r in filtered_restaurants:
        output.append(r[ID])

    return output
    


tests = [
    (
        [[1,4,1,40,10], [2,8,0,50,5], [3,8,1,30,4],
         [4,10,0,10,3], [5,1,1,15,1]],
        1, 50, 10,
        [3,1,5]
    ),
    (
        [[1,4,1,40,10], [2,8,0,50,5], [3,8,1,30,4],
         [4,10,0,10,3], [5,1,1,15,1]],
        0, 50, 10,
        [4,3,2,1,5]
    ),
    (
        [[1,4,1,40,10], [2,8,0,50,5], [3,8,1,30,4],
         [4,10,0,10,3], [5,1,1,15,1]],
        0, 30, 3,
        [4,5]
    ),
    (
        [[1,5,0,20,3]],
        1, 50, 10,
        []
    ),
]

for i, (restaurants, vegan, price, distance, expected) in enumerate(tests, 1):
    result = filterRestaurants(restaurants, vegan, price, distance)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )