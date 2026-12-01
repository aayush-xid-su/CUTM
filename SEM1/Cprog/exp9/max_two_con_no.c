#include <stdio.h>

int main() {
    int arr[] = {10, 20, 5, 30, 15, 25};
    int *ptr = arr;
    int maxsum = *ptr + *(ptr + 1);

    for (int i = 0; i < 5; i++) {
        int sum = *(ptr + i) + *(ptr + i + 1);

        if (sum > maxsum) {
            maxsum = sum;
        }
    }

    printf("Maximum consecutive sum = %d\n", maxsum);

    return 0;
}


/*

Start.
Declare and initialize an integer array.
Declare an integer pointer and initialize it with the address of the first array element.
Initialize maxsum with the sum of the first two array elements.
Traverse the array using the pointer, checking each pair of consecutive elements.
Calculate the sum of the current element and the next element.
Compare the current sum with maxsum.
If the current sum is greater than maxsum, update maxsum.
Increment the pointer to move to the next array position.
Repeat the process until all consecutive pairs are checked.
Display the maximum sum.
Stop.

*/