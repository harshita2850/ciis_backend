#include <bits/stdc++.h>
using namespace std;

int main() {
    long long t;
    cin >> t;

    long long n = sqrt(2 * t);
    bool flag = false;

    for (long long i = 1; i <= n; i++) {
        long long d = 2 * t - i * (i + 1);
        if (d < 0) continue;

        long double b = -0.5 + sqrt(1.0 + 4.0 * d) / 2.0;
        long long b_int = (long long)(b + 1e-9); 

        if (b_int * (b_int + 1) == d) {
            cout << i << " " << b_int << endl;
            flag = true;
            break;
        }
    }

    if (!flag) cout << -1 << endl;
}