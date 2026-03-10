#include <math.h>

double newton(double n) {

    double x = n;
    double tol = 0.000001;
    double diff;

    do {
        double x1 = 0.5 * (x + n/x);
        diff = fabs(x1 - x);
        x = x1;
    } while(diff > tol);

    return x;
}
