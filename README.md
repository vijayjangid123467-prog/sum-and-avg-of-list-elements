Project Title

Sum and Average of List Elements

Description

>This Python program accepts a list of integers from the user, stores them in a list, calculates the sum of all elements, and finds the average of the elements.

Features
>Takes the number of elements as input.
>Accepts list elements from the user.
>Stores elements in a list.
>Calculates the total sum of all elements.
>Calculates the average of the elements.
>Displays the list, sum, and average.


Source Code:Python
>n = int(input("Enter no. of element in list: "))

>list = []

>sum = 0
 

>for i in range(1, n + 1):

>x = int(input("Enter element: "))

>list.append(x)

>sum += x
 
>avg = sum / n
 
>print(list)

>print("Sum of list element:", sum)

>print("Avg of list element:", avg)

Sample Input
>Enter no. of element in list: 5
>Enter element: 10
>Enter element: 20
>Enter element: 30
>Enter element: 40
>Enter element: 50

Sample Output
>[10, 20, 30, 40, 50]
>Sum of list element: 150
>Avg of list element: 30.0

Algorithm
>Read the number of elements (n).
>Create an empty list.
>Initialize sum to 0.
>Use a loop to input elements and append them to the list.
>Add each element to sum.
>Calculate average using:
>average = sum / n

Display the list, sum, and average.
