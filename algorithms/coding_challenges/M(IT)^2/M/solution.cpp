#include <iostream>
#include <vector>
using namespace std;
int main() {
  int lines;
  cin >> lines;
  for (int i = 0; i < lines; i++) {
    int num;
    cin >> num;

    for (int j = 0; j < num; j++) {
      cout << "#";
      vector<string> middle(num - 2, ".");
      if (j == 0) {

      } else if (j <= std::floor(num/2)) {
        middle[j - 1] = '#';
        middle[num - 2 - j] = '#';
      }
      for (int k = 0; k < middle.size(); k++) {
        cout << middle[k];
      }
      cout << "#" << endl;
    }
  }
}

