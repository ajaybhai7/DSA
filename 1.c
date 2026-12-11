#include <stdio.h>

int main(){
    int n;
    printf("Enter a Number: ");
    scanf("%d", &n);
    if (n % 2 == 0)
        goto even;
    else
        goto odd;

    even:
        printf("Even Number\n");
        return  0;
    odd:
        printf("Odd Number\n");
        return 0;
}