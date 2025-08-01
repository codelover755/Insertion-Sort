my_list = [5,2,4,8,1,7]

for i in range(1,len(my_list)):
    key = my_list[i]
    j = i - 1
    while key < my_list[j] and j>= 0: #  alternate the sign if you want to sort in the opposite way
        my_list[j + 1] = my_list[j]
        j -= 1
    my_list[j+1] = key
    print(key)
    print(my_list)

"""
Algorithm for Insertion Sort:
1. Make your key value the second element in the list
2. Compare the key with elements before it
3. Shift all the values greater than the key to the right
4. Insert the key in the current position
5. Make the key the next element of the original list
6. Repeat steps 2-5 until all the elements in the original list, except the first one, are scanned"""