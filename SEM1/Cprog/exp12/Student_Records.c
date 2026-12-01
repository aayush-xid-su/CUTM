#include <stdio.h>

struct Student {
    int studentId;
    char studentName[100];
    int age;
    char course[100];
};

void addStudentRecord() {
    struct Student s;
    FILE *fp;

    fp = fopen("students.txt", "a");

    if (fp == NULL) {
        printf("Error opening file.\n");
        return;
    }

    printf("Enter Student ID: ");
    scanf("%d", &s.studentId);

    printf("Enter Student Name: ");
    scanf(" %[^\n]", s.studentName);

    printf("Enter Age: ");
    scanf("%d", &s.age);

    printf("Enter Course: ");
    scanf(" %[^\n]", s.course);

    fprintf(fp, "%d,%s,%d,%s\n",
            s.studentId, s.studentName, s.age, s.course);

    fclose(fp);

    printf("Student record added successfully.\n");
}

void displayStudentRecords() {
    struct Student s;
    FILE *fp;

    fp = fopen("students.txt", "r");

    if (fp == NULL) {
        printf("No records found.\n");
        return;
    }

    while (fscanf(fp, "%d,%99[^,],%d,%99[^\n]\n",
                  &s.studentId, s.studentName,
                  &s.age, s.course) == 4) {

        printf("\nStudent ID: %d", s.studentId);
        printf("\nName: %s", s.studentName);
        printf("\nAge: %d", s.age);
        printf("\nCourse: %s\n", s.course);
    }

    fclose(fp);
}

int main() {
    int choice;

    do {
        printf("\n===== Student Record Management =====\n");
        printf("1. Add Student Record\n");
        printf("2. Display Student Records\n");
        printf("3. Exit\n");

        printf("Enter your choice: ");
        scanf("%d", &choice);

        if (choice == 1) {
            addStudentRecord();
        }
        else if (choice == 2) {
            displayStudentRecords();
        }
        else if (choice == 3) {
            printf("Exiting the program.\n");
        }
        else {
            printf("Invalid choice. Please try again.\n");
        }

    } while (choice != 3);

    return 0;
}