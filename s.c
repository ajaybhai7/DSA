// #include <stdio.h>

// int main(){
//     int a;
//     printf("Enter a number: ");
//     scanf("%d", &a);
//     if(a % 2 == 0){
//         printf("%d >> Even Number", a);
//     }
//     else{
//         printf("%d >> Odd Number", a);
//     }
//     return 0;
// }

// #include <stdio.h>

// int main(){
//     int a, b, c;
//     printf("Enter Number: ");
//     scanf("%d %d %d", &a, &b, &c);
//     if(a>=b && a>=c){
//         printf("%d is Greater", a);
//     }
//     else if (b>=a && b>=c){
//         printf("%d is Greater", b);
//     }
//     else{
//         printf("%d is Greater", c);
//     }
//     return 0;
// }

// #include <stdio.h>
// #include <math.h>
// int main(){
//     float p, r, t, amount, si, ci;
//     printf("Enter (p, r, t)\n");
//     scanf("%f %f %f", &p, &r, &t);
//     si = (p*r*t)/100;
//     amount = p* pow((1+r/100), t);
//     ci = amount-p;
//     printf("Simple Interest = %.2f\n", si);
//     printf("Compound Interest = %.2f\n", ci);
//     return 0;
// }

// #include <stdio.h>

// int main(){
//     int a, fact = 1;
//     printf("Enter a Number: ");
//     scanf("%d", &a);
//     for(int i = 1; i<=a; i++){
//         fact = fact*i;
//     }
//     printf("%d\n", fact);
//     return 0;
// }

// #include <stdio.h>
// int main(){
//     int next=0, n;
//     printf("Enter a Fibonacci: ");
//     scanf("%d", &n);
//     for(int b=1; b<=n; b++){
//         next = b+next;
//         printf("%d\n", next);
//     }
//     return 0;
// }
// #include <stdio.h>
// int main() {
//     int n, a = 0, b = 1, next;
//     printf("Enter number of terms: ");
//     scanf("%d", &n);
//     for (int i = 1; i <= n; i++) {
//         printf("%d ", a);
//         next = a + b;
//         a = b;
//         b = next;
//     }
//     return 0;
// }

// #include <stdio.h>

// int main(){
//     int n, is_prime = 1;
//     printf("Enter Number: ");
//     scanf("%d", &n);
//     for(int i=2; i<=n; i++){
//         if(n%i == 0){
//             is_prime = 0;
//             break;
//         }
//     }
//     if (is_prime == 0){
//         printf("%d Number is not Prime\n", n);
//     }
//     else{
//         printf("%d Number is Prime\n", n);
//     }
//     return 0;
// }


#include <stdio.h>
#include <string.h>

int main() {
    char str[100];
    int i, len, flag = 1; // Maan liya ki string palindrome hai

    printf("Enter a string: ");
    scanf("%s", str);     // User se string input liya

    len = strlen(str);    // String ki length nikali

    // Sirf aadhe raste (len/2) tak aamne-saamne compare karo
    for (i = 0; i < len / 2; i++) {
        if (str[i] != str[len - 1 - i]) {
            flag = 0;     // Mismatch mila = palindrome nahi hai
            break;        // Loop yahin rok do
        }
    }

    if (flag == 1)
        printf("Palindrome\n");
    else
        printf("Not Palindrome\n");

    return 0;
}