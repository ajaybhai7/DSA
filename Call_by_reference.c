#include <stdio.h>

struct Employee{
    int id;
    char name[30];
    int days;
    float wage;
    float salary;
};

int main(){
    // Creating array for employees
    struct Employee emp[5];
    // Input and Calculation loop
    for(int i=0; i<5; i++){
        printf("\nEnter ID, Name, Days Worked, Daily Wages for employee %d: \n", i+1);
        scanf("%d %s %d %f", &emp[i].id, emp[i].name, &emp[i].days, &emp[i].wage);
        emp[i].salary = emp[i].wage*emp[i].days;
    }

    // Showing Output
    printf("\n========Employee Salary Detail=========\n");
    for(int i=0; i<5; i++){
        printf("ID: %d | Name: %s | Salary: %f \n", emp[i].id, emp[i].name, emp[i].salary);
    }
    return 0;
}