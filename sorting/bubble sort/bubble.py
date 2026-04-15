#bubble sort element
def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):

            #compare adjacent elements
            if arr[i] > arr[j + 1]:
                #swap if wrong order
                arr[j], arr[j + 1] = arr[j + i], arr[j]

    return arr

arr = list(map(int,input("enter elements:").split()))
sorted_arr = bubble_sort(arr)
print("sorted array:", sorted_arr)