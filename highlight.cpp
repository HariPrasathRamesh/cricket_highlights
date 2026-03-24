#include <bits/stdc++.h>
using namespace std;

struct Segment {
    int start, end, score;
};

bool compare(Segment a, Segment b) {
    return a.score > b.score;
}

bool isOverlap(Segment a, Segment b) {
    return max(a.start, b.start) < min(a.end, b.end);
}

int main() {
    ifstream inFile("input.txt");
    ofstream outFile("output.txt");

    vector<Segment> segments;
    int s, e, score;

    while (inFile >> s >> e >> score) {
        segments.push_back({s, e, score});
    }

    sort(segments.begin(), segments.end(), compare);

    vector<Segment> selected;
    int totalDuration = 0;

    for (auto &seg : segments) {
        int duration = seg.end - seg.start;

        if (totalDuration + duration > 900)
            continue;

        bool overlap = false;
        for (auto &sel : selected) {
            if (isOverlap(seg, sel)) {
                overlap = true;
                break;
            }
        }

        if (!overlap) {
            selected.push_back(seg);
            totalDuration += duration;
        }

        if (totalDuration >= 600)
            break;
    }

    for (auto &seg : selected) {
        outFile << seg.start << " " << seg.end << "\n";
    }

    outFile << "TOTAL_DURATION " << totalDuration << "\n";

    return 0;
}
