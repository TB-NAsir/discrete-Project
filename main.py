
#Group Members:
#Talha Bin Nasir (23i-0830)
#Muhammad Aqib Qureshi (23i-0654)

#R = 830 + 654 = 1484
#Pair Index = 154 (Ranks 11 and 12)
#Department A: 13(26 nodes, 279 edges)
#Department B: 16(25 nodes, 236 edges)
#Random Networks: 47
#Swap Multiplier: 7
#Swap Attempts: 1953(A), 1652(B)
#Random Seed: 1484

import random
import math
import matplotlib.pyplot as plt

# T1 - Load and clean dataset

edges = set()

total_edges = 0
self_loops = 0
duplicate_edges = 0

with open("data/email-Eu-core.txt", "r") as file:

    for line in file:

        u, v = map(int, line.split())

        total_edges += 1

        # Remove self-loops
        if u == v:
            self_loops += 1
            continue

        # Remove duplicate edges
        if (u, v) in edges:
            duplicate_edges += 1
            continue

        edges.add((u, v))


# Load department information

departments = {}

with open("data/email-Eu-core-department-labels.txt", "r") as file:

    for line in file:

        node, department = map(int, line.split())

        departments[node] = department


# Display preprocessing results

print("PREPROCESSING RESULTS")

print("Original edges:", total_edges)
print("Self-loops removed:", self_loops)
print("Duplicate edges removed:", duplicate_edges)
print("Clean edges:", len(edges))

print("Total people:", len(departments))
print("Total departments:", len(set(departments.values())))


# T1 - Calculate internal edges per department

department_edges = {}

# Initialize all departments with zero edges
for department in departments.values():
    department_edges[department] = 0

# Count internal edges
for u, v in edges:

    if departments[u] == departments[v]:

        department = departments[u]

        department_edges[department] += 1


# Sort departments by internal edges
# Higher edge count first
# Smaller department ID first when tied

top_20 = sorted(
    department_edges.items(),
    key=lambda x: (-x[1], x[0])
)[:20]


# Display top 20 departments

print("\nTOP 20 DEPARTMENTS")

for rank, (department, count) in enumerate(top_20):

    print(
        f"Rank {rank}: Department {department}, "
        f"Internal Edges: {count}"
    )


# T1 - Group parameters

R = 830 + 654

pair_number = R % 190

# Generate all 190 pairs in lexicographic order
pairs = []

for i in range(20):
    for j in range(i + 1, 20):
        pairs.append((i, j))

# Get assigned pair
i, j = pairs[pair_number]

department_A = top_20[i][0]
department_B = top_20[j][0]

random_networks = 20 + (R % 31)

swap_multiplier = 5 + (R % 6)

random_seed = R

print("\nGROUP PARAMETERS")

print("R:", R)
print("Pair number:", pair_number)
print("Pair indices:", (i, j))

print("Department A:", department_A)
print("Department B:", department_B)

print("Random networks:", random_networks)
print("Swap multiplier:", swap_multiplier)
print("Random seed:", random_seed)



# T2 - Build induced subgraphs

# Get nodes belonging to each department
department_A_nodes = set()
department_B_nodes = set()

for node, department in departments.items():

    if department == department_A:
        department_A_nodes.add(node)

    elif department == department_B:
        department_B_nodes.add(node)


# Get internal edges of Department A
department_A_edges = set()

for u, v in edges:

    if u in department_A_nodes and v in department_A_nodes:
        department_A_edges.add((u, v))


# Get internal edges of Department B
department_B_edges = set()

for u, v in edges:

    if u in department_B_nodes and v in department_B_nodes:
        department_B_edges.add((u, v))


# Display Department A
print("\nDEPARTMENT A SUBGRAPH")

print("Department ID:", department_A)
print("Number of nodes:", len(department_A_nodes))
print("Number of edges:", len(department_A_edges))


# Display Department B
print("\nDEPARTMENT B SUBGRAPH")

print("Department ID:", department_B)
print("Number of nodes:", len(department_B_nodes))
print("Number of edges:", len(department_B_edges))


# Verify internal edge counts against T1
assert len(department_A_edges) == top_20[i][1]
assert len(department_B_edges) == top_20[j][1]

print("\nT2 verification passed!")



# T3 - Triad Classification

# Calculate configuration code for one ordering
def get_code(x0, x1, x2, graph_edges):

    code = 0

    if (x0, x1) in graph_edges:
        code += 1

    if (x0, x2) in graph_edges:
        code += 2

    if (x1, x0) in graph_edges:
        code += 4

    if (x1, x2) in graph_edges:
        code += 8

    if (x2, x0) in graph_edges:
        code += 16

    if (x2, x1) in graph_edges:
        code += 32

    return code


# Classify a triad
def triad_class(a, b, c, graph_edges=None):

    if graph_edges is None:
        graph_edges = edges

    orderings = [
        (a, b, c),
        (a, c, b),
        (b, a, c),
        (b, c, a),
        (c, a, b),
        (c, b, a)
    ]

    codes = []

    for x0, x1, x2 in orderings:
        codes.append(get_code(x0, x1, x2, graph_edges))

    canonical_code = min(codes)

    classes = {
        3: 1,
        6: 2,
        7: 3,
        10: 4,
        11: 5,
        15: 6,
        21: 7,
        23: 8,
        25: 9,
        27: 10,
        30: 11,
        31: 12,
        63: 13
    }

    return classes.get(canonical_code)


# T3 - Testing
test_edges = {(1, 2), (1, 3)}

result = triad_class(1, 2, 3, test_edges)

print("\nT3 TEST")
print("Triad class:", result)

assert result == 1

print("T3 test passed!")


# T4 - Count Triad Classes

def count_triads(nodes, graph_edges):

    # Initialize all 13 classes with zero
    counts = {}

    for class_number in range(1, 14):
        counts[class_number] = 0

    # Build undirected neighbour lists
    neighbors = {}

    for node in nodes:
        neighbors[node] = set()

    for u, v in graph_edges:
        neighbors[u].add(v)
        neighbors[v].add(u)

    # Store unique connected triads
    triads = set()

    # Find pairs of neighbours for every node
    for node in nodes:

        neighbor_list = list(neighbors[node])

        for i in range(len(neighbor_list)):

            for j in range(i + 1, len(neighbor_list)):

                a = node
                b = neighbor_list[i]
                c = neighbor_list[j]

                # Sort nodes to avoid duplicate triads
                triad = tuple(sorted((a, b, c)))

                triads.add(triad)

    # Classify every unique triad
    for a, b, c in triads:

        class_number = triad_class(a, b, c, graph_edges)

        if class_number is not None:
            counts[class_number] += 1

    return counts


# Count Department A triads
department_A_counts = count_triads(
    department_A_nodes,
    department_A_edges
)

# Count Department B triads
department_B_counts = count_triads(
    department_B_nodes,
    department_B_edges
)


# Display T4 results
print("\nT4 - TRIAD COUNTS")

print("\nDepartment A:", department_A)
print("Class\tCount")

for class_number in range(1, 14):
    print(class_number, "\t", department_A_counts[class_number])


print("\nDepartment B:", department_B)
print("Class\tCount")

for class_number in range(1, 14):
    print(class_number, "\t", department_B_counts[class_number])


print("\nT4 completed successfully!")





# T5 - Degree-Preserving Randomization

# Computing in-degree and out-degree for every node
def get_degrees(nodes, graph_edges):

    in_degrees = {}
    out_degrees = {}

    for node in nodes:
        in_degrees[node] = 0
        out_degrees[node] = 0

    for u, v in graph_edges:
        out_degrees[u] += 1
        in_degrees[v] += 1

    return in_degrees, out_degrees

# Generate one randomized graph using double-edge swaps
def randomize(edges, attempts, seed):

    rng = random.Random(seed)

    # Maintain both a list (for fast uniform indexing) and a set (for O(1) lookup)
    edge_list = list(edges)
    edge_set = set(edges)

    num_edges = len(edge_list)

    for _ in range(attempts):

        # Pick two distinct edges (a, b) and (c, d) uniformly at random
        idx1, idx2 = rng.sample(range(num_edges), 2)

        a, b = edge_list[idx1]
        c, d = edge_list[idx2]

        # Reject if swap creates self-loops or duplicate edges
        if a == d or c == b or (a, d) in edge_set or (c, b) in edge_set:
            continue

        # Replace (a, b) and (c, d) with (a, d) and (c, b)
        edge_set.remove((a, b))
        edge_set.remove((c, d))

        edge_set.add((a, d))
        edge_set.add((c, b))

        edge_list[idx1] = (a, d)
        edge_list[idx2] = (c, b)

    return edge_set

# Test T5 on Department A
orig_in_A, orig_out_A = get_degrees(department_A_nodes, department_A_edges)

rand_edges_A = randomize(
    department_A_edges,
    swap_multiplier * len(department_A_edges),
    random_seed
)

rand_in_A, rand_out_A = get_degrees(department_A_nodes, rand_edges_A)

assert orig_in_A == rand_in_A
assert orig_out_A == rand_out_A

# Test T5 on Department B
orig_in_B, orig_out_B = get_degrees(department_B_nodes, department_B_edges)

rand_edges_B = randomize(
    department_B_edges,
    swap_multiplier * len(department_B_edges),
    random_seed
)

rand_in_B, rand_out_B = get_degrees(department_B_nodes, rand_edges_B)

assert orig_in_B == rand_in_B
assert orig_out_B == rand_out_B

# Display T5 verification results
print("\nT5 - RANDOMIZATION VERIFICATION")

print("Department A randomized edges:", len(rand_edges_A))
print("Department B randomized edges:", len(rand_edges_B))
print("T5 degree-preservation checks passed!")



# T6 - Compute Z-Scores

# Compute Z-scores for all 13 triad classes against the null model
def compute_z_scores(nodes, real_edges, real_counts, num_networks, swap_mult, base_seed):

    attempts = swap_mult * len(real_edges)

    # Store triad counts across all random networks for each class 1 to 13
    random_counts = {}

    for class_number in range(1, 14):
        random_counts[class_number] = []

    # Generate random networks and count triads in each
    for net_index in range(num_networks):

        # Use base_seed + net_index so every random network is distinct and reproducible
        rand_edges = randomize(real_edges, attempts, base_seed + net_index)

        counts = count_triads(nodes, rand_edges)

        for class_number in range(1, 14):
            random_counts[class_number].append(counts[class_number])

    # Calculate mean, population standard deviation, and Z-score for each class
    z_scores = {}

    for class_number in range(1, 14):

        values = random_counts[class_number]

        mean = sum(values) / num_networks

        # Population standard deviation (divide by N, as specified in Section 3)
        variance = sum((x - mean) ** 2 for x in values) / num_networks
        std_dev = math.sqrt(variance)

        if std_dev == 0:
            z_scores[class_number] = 0.0
        else:
            z_scores[class_number] = (real_counts[class_number] - mean) / std_dev

    return z_scores

# Compute Z-scores for Department A (Department 13)
department_A_z_scores = compute_z_scores(
    department_A_nodes,
    department_A_edges,
    department_A_counts,
    random_networks,
    swap_multiplier,
    random_seed
)

# Compute Z-scores for Department B (Department 16)
department_B_z_scores = compute_z_scores(
    department_B_nodes,
    department_B_edges,
    department_B_counts,
    random_networks,
    swap_multiplier,
    random_seed
)

# Display T6 results
print("\nT6 - Z-SCORES (R =", R, ")")

print("\nDepartment A:", department_A)
print("Class\tZ-Score")

for class_number in range(1, 14):
    print(f"{class_number}\t{department_A_z_scores[class_number]:.4f}")

print("\nDepartment B:", department_B)
print("Class\tZ-Score")

for class_number in range(1, 14):
    print(f"{class_number}\t{department_B_z_scores[class_number]:.4f}")

print("\nT6 completed successfully!")



# T7 - Grouped Bar Chart of Z-Scores

classes = list(range(1, 14))
z_vals_A = [department_A_z_scores[k] for k in classes]
z_vals_B = [department_B_z_scores[k] for k in classes]

x = list(range(len(classes)))
width = 0.38

fig, ax = plt.subplots(figsize=(11, 5.5))

ax.bar(
    [pos - width / 2 for pos in x],
    z_vals_A,
    width,
    label=f"Department {department_A} (A)"
)

ax.bar(
    [pos + width / 2 for pos in x],
    z_vals_B,
    width,
    label=f"Department {department_B} (B)"
)

# Dashed lines at Z = +2 (motif) and Z = -2 (anti-motif)
ax.axhline(2, color="red", linestyle="--", linewidth=1.2, label="Motif threshold (Z = +2)")
ax.axhline(-2, color="blue", linestyle="--", linewidth=1.2, label="Anti-motif threshold (Z = -2)")
ax.axhline(0, color="black", linewidth=0.8)

ax.set_xlabel("Triad Class (1-13)")
ax.set_ylabel("Z-Score")
ax.set_title(f"Network Motif Z-Scores: Department {department_A} vs Department {department_B} (R = {R})")
ax.set_xticks(x)
ax.set_xticklabels(classes)
ax.legend()
ax.grid(axis="y", linestyle=":", alpha=0.5)

plt.tight_layout()
plt.savefig(f"motif_zscores_R{R}.png", dpi=300)
plt.show()


