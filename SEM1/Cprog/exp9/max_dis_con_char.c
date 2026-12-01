#include <stdio.h>
#include <stdlib.h>

int main() {
    char arr[] = {'A', 'D', 'B', 'Z', 'F', 'M'};
    char *ptr = arr;
    int maxdist = 0, dist;

    for (int i = 0; i < 5; i++) {
        dist = abs(*(ptr + i) - *(ptr + i + 1));

        if (dist > maxdist) {
            maxdist = dist;
        }
    }

    printf("Maximum distance = %d\n", maxdist);

    return 0;
}



/*
Start.
Declare and initialize a character array.
Declare variables maxdist and dist.
Initialize maxdist to 0.
Traverse the character array using a loop.
Calculate the distance between the current character and the next character using their ASCII values.
If the calculated distance is greater than maxdist, update maxdist.
Repeat the process until all consecutive character pairs are checked.
Display the maximum distance.
Stop.
*/