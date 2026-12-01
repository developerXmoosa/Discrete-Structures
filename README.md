# CS1005 Discrete Structures - Fall 2026 Project
## Finding Network Motifs in an Email Network

Group members:
- Moosa Hussain, 25I-0547, Section A
- Abdul Rehman, 25I-0543, Section A

## Our parameters (R)

R is the sum of the last 4 digits of both our roll numbers.
R = 547 + 543 = 1090

From this:
- Pair index = R mod 190 = 140, which gives (i, j) = (9, 15)
- Department A = top20[9] = department 11 (339 internal edges)
- Department B = top20[15] = department 9 (146 internal edges)
- Number of random networks = 20 + (R mod 31) = 20 + 5 = 25
- Swap attempts per random network = (5 + R mod 6) x number of edges = 9 x edges
- Seed = R = 1090 (for each random network we use seed + r, r = 0..24; for
  department B we start from seed + 1000 so the two departments do not share
  the same random numbers)

After cleaning the dataset (removing self loops and duplicate edges), the full
graph has 24,929 edges instead of the original 25,571.

Department A (dept 11) subgraph: 29 nodes, 339 edges
Department B (dept 9) subgraph: 32 nodes, 146 edges

## How to run the code

You need Python 3 and matplotlib. networkx is only needed for the optional
validation script.

Put the two SNAP dataset files (email-Eu-core.txt.gz and
email-Eu-core-department-labels.txt.gz, or the already extracted .txt files)
in the src folder. Make sure the results folder exists next to src. Then go
into the src folder and run:

```
python3 params.py
python3 triads.py
python3 randomize.py
python3 analysis.py <edges_file> <department_labels_file>
python3 validate_with_networkx.py <edges_file> <department_labels_file>
```

analysis.py does the main work: it computes our parameters, builds both
department subgraphs, counts all 13 triad classes, generates 25 random graphs
for each department, computes Z-scores and saves the chart.

Results get saved in the results folder: results_table.csv (counts and
Z-scores), motif_zscores.png (the chart), and parameters.txt.
networkx_validation.txt is the output of the validation script.

validate_with_networkx.py checks our triad counts against networkx's built in
triadic_census function. We use it only to check our T4 counts, as the project
rules allow. networkx orders the classes differently, so the script maps our
13 classes to its labels. Our counts matched in all 26 cases (13 classes for
each of the 2 departments). It is not used to compute any of the results.

## What's in each file

- params.py: our R value and the numbers calculated from it.
- triads.py: the triad_class function. For a triple of nodes it checks all 6
  orderings, builds a 6 bit number for each one based on which edges exist,
  and takes the minimum. That minimum number tells us which of the 13 classes
  the triad belongs to.
- graph_utils.py: loads the edge list and department labels, removes self
  loops and duplicate edges, ranks the departments, builds the subgraph for a
  department, and counts all triads by checking pairs of neighbours of each
  node instead of checking every possible group of 3 nodes.
- randomize.py: generates a random graph with the same in and out degree for
  every node, by repeatedly picking two edges and swapping their endpoints if
  it does not create a duplicate edge or a self loop.
- analysis.py: runs everything together, computes the Z-scores and produces
  the final numbers and chart.
- validate_with_networkx.py: extra check against networkx (see above).

## Results

Z-scores (real count compared with the 25 random graphs):

```
class   dept 11 (A)   dept 9 (B)
  1        -1.74         -7.32
  2        -3.29         -6.80
  3         1.22         -2.83
  4        -2.14         -6.73
  5        -2.66         -3.52
  6        -2.60         -3.17
  7        -1.68         -4.94
  8         2.48         10.74
  9        -1.31         -3.96
 10        -4.00         -4.66
 11        -0.43         -2.62
 12        -3.74         -0.74
 13         6.17          8.75
```

Only two classes are above +2 in both departments: class 8 (two reciprocal
pairs that share one person, while the other two people do not email each
other) and class 13 (three people who all email each other both ways). These
are the motifs. Class 3 in department 11 is slightly positive (1.22) but not
significant.

Most of the other classes are negative. In department 11 classes 2, 4, 5, 6,
10 and 12 are below -2, and in department 9 ten classes are below -2 (all
except 8, 12 and 13). These are anti-motifs. This includes the feed-forward
loop (class 5), which is an anti-motif in both departments.

How the departments communicate differently (T8): in both departments the
emails are mostly reciprocal. Shapes built from mutual pairs (classes 8 and
13) show up far more than in random graphs with the same degrees, and most
shapes made of one-way emails (chains, stars and the feed-forward loop) show
up less. Department 9 shows this much more strongly than department 11: its
class 8 score is 10.7 compared to 2.5, and it has ten anti-motif classes
compared to six. Department 11 is denser and has somewhat more one-way
communication mixed in.

## Limitations

Department 11 is a dense graph, so most swap attempts are rejected (only
98 of 3,051 were accepted in our run) and its random graphs stay fairly
close to the original. We kept the parameters given in the project statement,
but the Z-scores for department 11, especially class 8 (2.48), should be read
with some caution. With only 25 random graphs the Z-scores are also not very
precise.

## Contributions

- Moosa Hussain: params.py, triads.py (triad classification), graph_utils.py
  (loading, cleaning, department subgraphs, triad census),
  validate_with_networkx.py
- Abdul Rehman: randomize.py (degree preserving randomization), analysis.py
  (Z-scores, chart and result files)

## Notes

- Self loops and duplicate edges were removed before anything else, as the
  project statement says to do.
- The classification, counting, randomization and Z-score logic is all
  written by us. networkx is only used in the separate validation script to
  double check our counts.
