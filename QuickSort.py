def partition(array, low, high):
    print("===== Partition call ========\n")
    print("array ",array," Low ", low, " High ", high, " \n")
    pivot = array[high]
    i = low - 1
    print("\n pivot = ",pivot,'\n')

    print ("\n i=low-1 before the loop => ", i,"\n")
    print("\n========Loop==========\n")

    for j in range(low, high):
        print("i = ",i," j = ", j, " array[j] = ",array[j])
        if array[j] <= pivot:
            print ("\n array[i] <= pivot checked, i++ ")
            i += 1
            array[i], array[j] = array[j], array[i]
            print("\n ar[i], ar[j] = ar[j], ar[i] \n")
            print("new ar[i]=", array[i]," new ar[j]=",array[j],"\n")

    array[i+1], array[high] = array[high], array[i+1]
    print("\n======= Out of the loop before return ======\n\n arr[i+1], arr[high] = arr[high],arr[i+1]\n")
    print("\n ar[i+1] = ",array[i+1], " ar[high] = ",array[high],"\n")
    print("\n i+1 = ",i+1,"\n")
    return i+1

def quicksort(array, low=0, high=None):
    print("\n===== QuickSort call ========\n")
    if high is None:
        high = len(array) - 1
        print(" First High is ", high, " Low is ",low, "\n")


    if low < high:
        print("Low < High ? ",low," < ",high,"\n")
        pivot_index = partition(array, low, high)
        print("Pivot index ",pivot_index,"\n")
        quicksort(array, low, pivot_index-1)
        quicksort(array, pivot_index+1, high)

my_array = [64, 34, 25, 12, 22, 11, 90, 5]
quicksort(my_array)
print("Sorted array:", my_array)