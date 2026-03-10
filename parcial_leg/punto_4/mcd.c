#include <stdio.h>
#include <time.h>

long long mcd(long long a, long long b) {
    if (b == 0)
        return a;
    return mcd(b, a % b);
}

int main() {

    clock_t inicio = clock();

    for (long long i = 0; i < 50000000; i++) {
        long long x = mcd(1836311903, 1134903170);
    }

    clock_t fin = clock();

    double tiempo = (double)(fin - inicio) / CLOCKS_PER_SEC;

    printf("Tiempo C: %.4f segundos\n", tiempo);

    return 0;
}
