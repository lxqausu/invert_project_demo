#include<bits/stdc++.h>
using namespace std;

int main() {
    const char* in = "D:\\handsome_boy.ppm";
    const char* out = "D:\\handsome_boy_gray.ppm";
    ifstream fin(in);
    ofstream fout(out);

    string magic;
    int w, h, maxVal;
    fin >> magic >> w >> h >> maxVal;
    fout << "P3\n" << w << " " << h << "\n" << maxVal << "\n";

    int r, g, b, cnt = 0;
    while (fin >> r >> g >> b) {
        int gray = (299 * r + 587 * g + 114 * b) / 1000;
        gray = max(0, min(gray, maxVal));
        fout << gray << " " << gray << " " << gray;
        cnt++;
        if (cnt % w == 0) fout << "\n";
        else fout << " ";
    }

    return 0;
}