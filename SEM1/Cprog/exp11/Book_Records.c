#include <stdio.h>

struct Book {
    int id;
    char name[50];
    char author[50];
    int availability;
};

int main() {
    struct Book b[100];
    int n;

    printf("Enter number of books: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        printf("\nEnter details of Book %d:\n", i + 1);

        printf("Book ID: ");
        scanf("%d", &b[i].id);

        printf("Book Name: ");
        scanf(" %[^\n]", b[i].name);

        printf("Author Name: ");
        scanf(" %[^\n]", b[i].author);

        printf("Availability (1 = Available, 0 = Not Available): ");
        scanf("%d", &b[i].availability);
    }

    printf("\n===== Library Books =====\n");

    for (int i = 0; i < n; i++) {
        printf("\nBook ID: %d", b[i].id);
        printf("\nBook Name: %s", b[i].name);
        printf("\nAuthor: %s", b[i].author);

        if (b[i].availability == 1)
            printf("\nAvailability: Available\n");
        else
            printf("\nAvailability: Not Available\n");
    }

    return 0;
}