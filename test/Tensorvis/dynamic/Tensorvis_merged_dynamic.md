# Merged Dynamic Analysis Reports

This document aggregates dynamic analysis outputs and removes exact-duplicate reports.

## Table of contents
- [Documentation for `TensorVis.vis`](#Documentation_for_TensorVis.vis) — Tensorvis_dynamic_2_file_.._TensorVis_TensorVis_vis.py_candidate_3_vis.py.md
- [Documentation for `TensorVis.cli`](#Documentation_for_TensorVis.cli) — Tensorvis_dynamic_3_file_.._TensorVis_TensorVis_cli.py_candidate_1_TensorVis.cli.md, Tensorvis_dynamic_3_file_.._TensorVis_TensorVis_cli.py_candidate_3_cli.py.md
- [Documentation for `TensorVis.op_viz`](#Documentation_for_TensorVis.op_viz) — Tensorvis_dynamic_4_file_.._TensorVis_TensorVis_op_viz.py_candidate_1_TensorVis.op_viz.md, Tensorvis_dynamic_4_file_.._TensorVis_TensorVis_op_viz.py_candidate_3_op_viz.py.md
- [Documentation for `op_viz`](#Documentation_for_op_viz) — Tensorvis_dynamic_4_file_.._TensorVis_TensorVis_op_viz.py_candidate_2_op_viz.md

---

## Documentation for `TensorVis.vis`

**Sources:**
- Tensorvis_dynamic_2_file_.._TensorVis_TensorVis_vis.py_candidate_3_vis.py.md

<!-- source: Tensorvis_dynamic_2_file_.._TensorVis_TensorVis_vis.py_candidate_3_vis.py.md -->

# Documentation for `TensorVis.vis`
> **Discovered via:** `file` (original input: `../TensorVis/TensorVis/vis.py`)

> **Note:** Analyzed local file/package at `/data2/TensorVis/TensorVis/vis.py`.

**File Path:** `/data2/TensorVis/TensorVis/vis.py`

## 🧾 Metadata & Diagnostics
- **Used candidate:** `TensorVis.vis` (constructed_from_file)
### Tried Candidates
| Candidate | Hint | Status | Error |
| :--- | :--- | :--- | :--- |
| `TensorVis.vis` | constructed_from_file | success | `` |

- **Run Mode:** dynamic import (module)
### sys.path (top 10 entries)
```text
/
/data2
/data2/TensorVis
/data2/TensorVis/TensorVis
/home/nicai_zht/miniconda3/envs/zht/bin
/home/nicai_zht/software/AIUPred-2.1.2
/home/nicai_zht/miniconda3/envs/zht/lib/python313.zip
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13/lib-dynload
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13/site-packages
```

## 🚦 Navigator: How to Drive
This section helps you understand how to run this library from the command line or entry points.
- ✅ **Script Entry Point**: This module contains an `if __name__ == '__main__':` block, meaning it can be run directly.

### 🐍 Python API Usage (Inferred)
Since no CLI entry point was found, here are the likely **Python API entry points** for your script:

#### 🚀 Top 10 Recommended Entry Points
| Type | API | Description |
| :--- | :--- | :--- |
| `C` | **TensorVis.vis.DLTensorInspector**(**tensor**, name) | 【深度学习张量全能显微镜】(Deep Learning Tensor Inspector) |
| `C` | **TensorVis.vis.product**(**iterables**, repeat) | Cartesian product of input iterables.  Equivalent to nested for-loops. |

> **Note:** Bold parameters are required. Others are optional.

#### 🧩 Code Snippets (Auto-Generated)
```python
import TensorVis.vis

# --- Top 10 Core Classes Initialization ---
# 1. DLTensorInspector
dltensorinspector = TensorVis.vis.DLTensorInspector(tensor=...)

# 2. product
product = TensorVis.vis.product(iterables=...)

```

_No explicit `argparse` configuration detected in the main module._


## 📊 Network & Architecture Analysis
### 🌍 Top 20 External Dependencies
| Library | Usage Count |
| :--- | :--- |
| **_frozen_importlib_external** | 1 |
| **_frozen_importlib** | 1 |
| **itertools** | 1 |


### 🕸️ Network Metrics (Advanced)
#### 👑 Top 20 Modules by PageRank (Authority)
| Rank | Module | Score | Type | Role |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `_frozen_importlib_external` | 0.2646 | External | External Lib |
| 2 | `_frozen_importlib` | 0.2646 | External | External Lib |
| 3 | `itertools` | 0.2646 | External | External Lib |
| 4 | `TensorVis.vis` | 0.2062 | Internal | Data Processing |


### 🗺️ Dependency & Architecture Map
```mermaid
graph TD
    classDef core fill:#f96,stroke:#333,stroke-width:2px;
    classDef external fill:#9cf,stroke:#333,stroke-width:1px;
    id_2["vis"] -.-> id_1["_frozen_importlib_external"]
    class id_2 core;
    class id_1 external;
    id_2["vis"] -.-> id_0["_frozen_importlib"]
    class id_2 core;
    class id_0 external;
    id_2["vis"] -.-> id_3["itertools"]
    class id_2 core;
    class id_3 external;
```

## 🚀 Global Execution Flow & Extraction Guide
This graph visualizes how data flows between functions across the entire project.
```mermaid
graph TD
    classDef main fill:#f9f,stroke:#333,stroke-width:2px;
    classDef func fill:#fff,stroke:#333,stroke-width:1px;
    f_2["inspect"] --> f_1["_guess_dim_names"]
    class f_2 func;
    class f_1 func;
    f_0["Main_Script"] --> f_2["inspect"]
    class f_0 main;
    class f_2 func;
    f_0["Main_Script"] --> f_3["visualize"]
    class f_0 main;
    class f_3 func;
```

### ✂️ Navigator: Snippet Extractor
Want to use a specific function without the whole library? Here is the **Dependency Closure** for **Top 20** key functions.
#### To extract `Main_Script`:
> You need these **4** components:
`Main_Script, _guess_dim_names, inspect, visualize`

#### To extract `inspect`:
> You need these **2** components:
`_guess_dim_names, inspect`

## 📑 Top-Level API Contents & Logic Flow
### 📦 Classes
#### `class DLTensorInspector(tensor, name='Tensor')`
【深度学习张量全能显微镜】(Deep Learning Tensor Inspector)

| Method | Signature | Description |
| :--- | :--- | :--- |
| **__init__** | `(self, tensor, name='Tensor')` | Initialize self.  See help(type(self)) for accurate signature. |
| **inspect** | `(self)` | 打印全面诊断报告 |
| **visualize** | `(self)` | 可视化面板：分布、热力图、谱分析 |

---

## Documentation for `TensorVis.cli`

**Sources:**
- Tensorvis_dynamic_3_file_.._TensorVis_TensorVis_cli.py_candidate_1_TensorVis.cli.md
- Tensorvis_dynamic_3_file_.._TensorVis_TensorVis_cli.py_candidate_3_cli.py.md

<!-- source: Tensorvis_dynamic_3_file_.._TensorVis_TensorVis_cli.py_candidate_1_TensorVis.cli.md -->

# Documentation for `TensorVis.cli`
> **Discovered via:** `file` (original input: `../TensorVis/TensorVis/cli.py`)

> **Note:** Resolved as `module` for `TensorVis.cli`.

**File Path:** `/data2/TensorVis/TensorVis/cli.py`

## 🧾 Metadata & Diagnostics
- **Used candidate:** `TensorVis.cli` (resolved)
### Tried Candidates
| Candidate | Hint | Status | Error |
| :--- | :--- | :--- | :--- |
| `TensorVis.cli` | resolved | success | `` |

- **Run Mode:** dynamic import (module)
### sys.path (top 10 entries)
```text
/
/data2
/data2/TensorVis
/data2/TensorVis/TensorVis
/home/nicai_zht/miniconda3/envs/zht/bin
/home/nicai_zht/software/AIUPred-2.1.2
/home/nicai_zht/miniconda3/envs/zht/lib/python313.zip
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13/lib-dynload
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13/site-packages
```

## 🚦 Navigator: How to Drive
This section helps you understand how to run this library from the command line or entry points.
- ✅ **Script Entry Point**: This module contains an `if __name__ == '__main__':` block, meaning it can be run directly.

### 🐍 Python API Usage (Inferred)
Since no CLI entry point was found, here are the likely **Python API entry points** for your script:

#### 🚀 Top 10 Recommended Entry Points
| Type | API | Description |
| :--- | :--- | :--- |
| `ƒ` | **TensorVis.cli.inspect_random**(shape, name) | Generate a random tensor of the specified shape and run the inspector. |
| `ƒ` | **TensorVis.cli.viz_broadcast**(shape_a, shape_b) | Visualize Broadcasting Addition: A + B |
| `ƒ` | **TensorVis.cli.viz_matmul**(m, k, n) | Visualize Matrix Multiplication: (M, K) @ (K, N) -> (M, N) |
| `ƒ` | **TensorVis.cli.viz_relu**(shape) | Visualize ReLU Activation |
| `C` | **TensorVis.cli.DLTensorInspector**(**tensor**, name) | 【深度学习张量全能显微镜】(Deep Learning Tensor Inspector) |
| `C` | **TensorVis.cli.OpVisualizer**() | 【张量手术台】(Tensor Operation Visualizer) |

> **Note:** Bold parameters are required. Others are optional.

#### 🧩 Code Snippets (Auto-Generated)
```python
import TensorVis.cli

# --- Top 10 Ranked Functions ---
# 1. inspect_random
result_1 = TensorVis.cli.inspect_random()

# 2. viz_broadcast
result_2 = TensorVis.cli.viz_broadcast()

# 3. viz_matmul
result_3 = TensorVis.cli.viz_matmul()

# 4. viz_relu
result_4 = TensorVis.cli.viz_relu()

# --- Top 10 Core Classes Initialization ---
# 1. DLTensorInspector
dltensorinspector = TensorVis.cli.DLTensorInspector(tensor=...)

# 2. OpVisualizer
opvisualizer = TensorVis.cli.OpVisualizer()

```

_No explicit `argparse` configuration detected in the main module._


## 📊 Network & Architecture Analysis
### 🌍 Top 20 External Dependencies
| Library | Usage Count |
| :--- | :--- |
| **typer** | 3 |
| **TensorVis** | 2 |
| **_frozen_importlib_external** | 1 |
| **_frozen_importlib** | 1 |


### 🕸️ Network Metrics (Advanced)
#### 👑 Top 20 Modules by PageRank (Authority)
| Rank | Module | Score | Type | Role |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `TensorVis` | 0.2073 | External | External Lib |
| 2 | `_frozen_importlib_external` | 0.2073 | External | External Lib |
| 3 | `_frozen_importlib` | 0.2073 | External | External Lib |
| 4 | `typer` | 0.2073 | External | External Lib |
| 5 | `TensorVis.cli` | 0.1709 | Internal | Data Processing |


### 🗺️ Dependency & Architecture Map
```mermaid
graph TD
    classDef core fill:#f96,stroke:#333,stroke-width:2px;
    classDef external fill:#9cf,stroke:#333,stroke-width:1px;
    id_0["cli"] -.-> id_3["TensorVis"]
    class id_0 core;
    class id_3 external;
    id_0["cli"] -.-> id_2["_frozen_importlib_external"]
    class id_0 core;
    class id_2 external;
    id_0["cli"] -.-> id_1["_frozen_importlib"]
    class id_0 core;
    class id_1 external;
    id_0["cli"] -.-> id_4["typer"]
    class id_0 core;
    class id_4 external;
```

## 🚀 Global Execution Flow & Extraction Guide
This graph visualizes how data flows between functions across the entire project.
```mermaid
graph TD
    classDef main fill:#f9f,stroke:#333,stroke-width:2px;
    classDef func fill:#fff,stroke:#333,stroke-width:1px;
    f_1["inspect_random"] --> f_0["inspect"]
    class f_1 func;
    class f_0 func;
    f_1["inspect_random"] --> f_2["visualize"]
    class f_1 func;
    class f_2 func;
    f_6["viz_matmul"] -->|A<br>B| f_4["visualize_matmul"]
    class f_6 func;
    class f_4 func;
    f_5["viz_broadcast"] -->|A<br>B| f_3["visualize_broadcast_add"]
    class f_5 func;
    class f_3 func;
```

### ✂️ Navigator: Snippet Extractor
Want to use a specific function without the whole library? Here is the **Dependency Closure** for **Top 20** key functions.
#### To extract `inspect_random`:
> You need these **3** components:
`inspect, inspect_random, visualize`

#### To extract `viz_matmul`:
> You need these **2** components:
`visualize_matmul, viz_matmul`

#### To extract `viz_broadcast`:
> You need these **2** components:
`visualize_broadcast_add, viz_broadcast`

## 📑 Top-Level API Contents & Logic Flow
### 🔧 Functions
#### `inspect_random(shape: List[int] = <typer.models.OptionInfo object at 0x77291fd66210>, name: str = <typer.models.OptionInfo object at 0x77291fd66350>)`
> Generate a random tensor of the specified shape and run the inspector.
<details><summary>Full Docstring</summary>

```text
Generate a random tensor of the specified shape and run the inspector.
```
</details>


**Logic Flow:**
```mermaid
flowchart TD
    classDef input fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,rx:5,ry:5;
    classDef process fill:#fff,stroke:#bdbdbd,stroke-width:1px;
    classDef core_process fill:#fff9c4,stroke:#fbc02d,stroke-width:2px,rx:5,ry:5;
    classDef decision fill:#f3e5f5,stroke:#7b1fa2,stroke-width:1px,rx:5,ry:5,stroke-dasharray: 5 5;
    classDef output fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,rx:5,ry:5;
    Input(["<b>Input Data</b><br/>• shape: List[int]<br/>• name: str"]):::input
    Node1["Call: print"]:::process
    Input -->|"shape"| Node1
    Node2["<b>Call:</b> obj.astype<br/>⬇<br/>data"]:::process
    Input -->|"shape"| Node2
    Node3["Assign<br/>⬇<br/>mask"]:::process
    Input -->|"shape"| Node3
    Node4["<b>Call:</b> DLTensorInspector<br/>⬇<br/>inspector"]:::process
    Input -->|"name"| Node4
    Node2 -->|"data"| Node4
    Node5["Call: inspector.inspect"]:::process
    Node4 -->|"inspector"| Node5
    Node6["Call: inspector.visualize"]:::process
    Node4 -->|"inspector"| Node6
```

#### `viz_broadcast(shape_a: List[int] = <typer.models.OptionInfo object at 0x77291fd66ad0>, shape_b: List[int] = <typer.models.OptionInfo object at 0x77291fd66c10>)`
> Visualize Broadcasting Addition: A + B
<details><summary>Full Docstring</summary>

```text
Visualize Broadcasting Addition: A + B
```
</details>


**Logic Flow:**
```mermaid
flowchart TD
    classDef input fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,rx:5,ry:5;
    classDef process fill:#fff,stroke:#bdbdbd,stroke-width:1px;
    classDef core_process fill:#fff9c4,stroke:#fbc02d,stroke-width:2px,rx:5,ry:5;
    classDef decision fill:#f3e5f5,stroke:#7b1fa2,stroke-width:1px,rx:5,ry:5,stroke-dasharray: 5 5;
    classDef output fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,rx:5,ry:5;
    Input(["<b>Input Data</b><br/>• shape_a: List[int]<br/>• shape_b: List[int]"]):::input
    Node1["Call: print"]:::process
    Input -->|"shape_b"| Node1
    Input -->|"shape_a"| Node1
    Node2["<b>Call:</b> obj.astype<br/>⬇<br/>A"]:::process
    Input -->|"shape_a"| Node2
    Node3["<b>Call:</b> obj.astype<br/>⬇<br/>B"]:::process
    Input -->|"shape_b"| Node3
    Node4["Call: OpVisualizer.visualize_broadcast_add"]:::process
    Node3 -->|"B"| Node4
    Node2 -->|"A"| Node4
```

#### `viz_matmul(m: int = <typer.models.OptionInfo object at 0x77291fd665d0>, k: int = <typer.models.OptionInfo object at 0x77291fd66710>, n: int = <typer.models.OptionInfo object at 0x77291fd66850>)`
> Visualize Matrix Multiplication: (M, K) @ (K, N) -> (M, N)
<details><summary>Full Docstring</summary>

```text
Visualize Matrix Multiplication: (M, K) @ (K, N) -> (M, N)
```
</details>


**Logic Flow:**
```mermaid
flowchart TD
    classDef input fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,rx:5,ry:5;
    classDef process fill:#fff,stroke:#bdbdbd,stroke-width:1px;
    classDef core_process fill:#fff9c4,stroke:#fbc02d,stroke-width:2px,rx:5,ry:5;
    classDef decision fill:#f3e5f5,stroke:#7b1fa2,stroke-width:1px,rx:5,ry:5,stroke-dasharray: 5 5;
    classDef output fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,rx:5,ry:5;
    Input(["<b>Input Data</b><br/>• m: int<br/>• k: int<br/>• n: int"]):::input
    Node1["Call: print"]:::process
    Input -->|"k"| Node1
    Input -->|"n"| Node1
    Input -->|"m"| Node1
    Node2["<b>Call:</b> obj.astype<br/>⬇<br/>A"]:::process
    Input -->|"k"| Node2
    Input -->|"m"| Node2
    Node3["<b>Call:</b> obj.astype<br/>⬇<br/>B"]:::process
    Input -->|"n"| Node3
    Input -->|"k"| Node3
    Node4["Call: OpVisualizer.visualize_matmul"]:::process
    Node3 -->|"B"| Node4
    Node2 -->|"A"| Node4
```

#### `viz_relu(shape: List[int] = <typer.models.OptionInfo object at 0x77291fd66d50>)`
> Visualize ReLU Activation
<details><summary>Full Docstring</summary>

```text
Visualize ReLU Activation
```
</details>


**Logic Flow:**
```mermaid
flowchart TD
    classDef input fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,rx:5,ry:5;
    classDef process fill:#fff,stroke:#bdbdbd,stroke-width:1px;
    classDef core_process fill:#fff9c4,stroke:#fbc02d,stroke-width:2px,rx:5,ry:5;
    classDef decision fill:#f3e5f5,stroke:#7b1fa2,stroke-width:1px,rx:5,ry:5,stroke-dasharray: 5 5;
    classDef output fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,rx:5,ry:5;
    Input(["<b>Input Data</b><br/>• shape: List[int]"]):::input
    Node1["Call: print"]:::process
    Input -->|"shape"| Node1
    Node2["<b>Op:</b> Mult<br/>⬇<br/>A"]:::process
    Input -->|"shape"| Node2
    Node3["Call: OpVisualizer.visualize_activation"]:::process
    Node2 -->|"A"| Node3
```

---
<!-- source: Tensorvis_dynamic_3_file_.._TensorVis_TensorVis_cli.py_candidate_3_cli.py.md -->

# Documentation for `TensorVis.cli`
> **Discovered via:** `file` (original input: `../TensorVis/TensorVis/cli.py`)

> **Note:** Analyzed local file/package at `/data2/TensorVis/TensorVis/cli.py`.

**File Path:** `/data2/TensorVis/TensorVis/cli.py`

## 🧾 Metadata & Diagnostics
- **Used candidate:** `TensorVis.cli` (constructed_from_file)
### Tried Candidates
| Candidate | Hint | Status | Error |
| :--- | :--- | :--- | :--- |
| `TensorVis.cli` | constructed_from_file | success | `` |

- **Run Mode:** dynamic import (module)
### sys.path (top 10 entries)
```text
/
/data2
/data2/TensorVis
/data2/TensorVis/TensorVis
/home/nicai_zht/miniconda3/envs/zht/bin
/home/nicai_zht/software/AIUPred-2.1.2
/home/nicai_zht/miniconda3/envs/zht/lib/python313.zip
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13/lib-dynload
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13/site-packages
```

## 🚦 Navigator: How to Drive
This section helps you understand how to run this library from the command line or entry points.
- ✅ **Script Entry Point**: This module contains an `if __name__ == '__main__':` block, meaning it can be run directly.

### 🐍 Python API Usage (Inferred)
Since no CLI entry point was found, here are the likely **Python API entry points** for your script:

#### 🚀 Top 10 Recommended Entry Points
| Type | API | Description |
| :--- | :--- | :--- |
| `ƒ` | **TensorVis.cli.inspect_random**(shape, name) | Generate a random tensor of the specified shape and run the inspector. |
| `ƒ` | **TensorVis.cli.viz_broadcast**(shape_a, shape_b) | Visualize Broadcasting Addition: A + B |
| `ƒ` | **TensorVis.cli.viz_matmul**(m, k, n) | Visualize Matrix Multiplication: (M, K) @ (K, N) -> (M, N) |
| `ƒ` | **TensorVis.cli.viz_relu**(shape) | Visualize ReLU Activation |
| `C` | **TensorVis.cli.DLTensorInspector**(**tensor**, name) | 【深度学习张量全能显微镜】(Deep Learning Tensor Inspector) |
| `C` | **TensorVis.cli.OpVisualizer**() | 【张量手术台】(Tensor Operation Visualizer) |

> **Note:** Bold parameters are required. Others are optional.

#### 🧩 Code Snippets (Auto-Generated)
```python
import TensorVis.cli

# --- Top 10 Ranked Functions ---
# 1. inspect_random
result_1 = TensorVis.cli.inspect_random()

# 2. viz_broadcast
result_2 = TensorVis.cli.viz_broadcast()

# 3. viz_matmul
result_3 = TensorVis.cli.viz_matmul()

# 4. viz_relu
result_4 = TensorVis.cli.viz_relu()

# --- Top 10 Core Classes Initialization ---
# 1. DLTensorInspector
dltensorinspector = TensorVis.cli.DLTensorInspector(tensor=...)

# 2. OpVisualizer
opvisualizer = TensorVis.cli.OpVisualizer()

```

_No explicit `argparse` configuration detected in the main module._


## 📊 Network & Architecture Analysis
### 🌍 Top 20 External Dependencies
| Library | Usage Count |
| :--- | :--- |
| **typer** | 3 |
| **TensorVis** | 2 |
| **_frozen_importlib_external** | 1 |
| **_frozen_importlib** | 1 |


### 🕸️ Network Metrics (Advanced)
#### 👑 Top 20 Modules by PageRank (Authority)
| Rank | Module | Score | Type | Role |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `TensorVis` | 0.2073 | External | External Lib |
| 2 | `_frozen_importlib_external` | 0.2073 | External | External Lib |
| 3 | `_frozen_importlib` | 0.2073 | External | External Lib |
| 4 | `typer` | 0.2073 | External | External Lib |
| 5 | `TensorVis.cli` | 0.1709 | Internal | Data Processing |


### 🗺️ Dependency & Architecture Map
```mermaid
graph TD
    classDef core fill:#f96,stroke:#333,stroke-width:2px;
    classDef external fill:#9cf,stroke:#333,stroke-width:1px;
    id_0["cli"] -.-> id_3["TensorVis"]
    class id_0 core;
    class id_3 external;
    id_0["cli"] -.-> id_2["_frozen_importlib_external"]
    class id_0 core;
    class id_2 external;
    id_0["cli"] -.-> id_1["_frozen_importlib"]
    class id_0 core;
    class id_1 external;
    id_0["cli"] -.-> id_4["typer"]
    class id_0 core;
    class id_4 external;
```

## 🚀 Global Execution Flow & Extraction Guide
This graph visualizes how data flows between functions across the entire project.
```mermaid
graph TD
    classDef main fill:#f9f,stroke:#333,stroke-width:2px;
    classDef func fill:#fff,stroke:#333,stroke-width:1px;
    f_1["inspect_random"] --> f_0["inspect"]
    class f_1 func;
    class f_0 func;
    f_1["inspect_random"] --> f_2["visualize"]
    class f_1 func;
    class f_2 func;
    f_6["viz_matmul"] -->|A<br>B| f_4["visualize_matmul"]
    class f_6 func;
    class f_4 func;
    f_5["viz_broadcast"] -->|A<br>B| f_3["visualize_broadcast_add"]
    class f_5 func;
    class f_3 func;
```

### ✂️ Navigator: Snippet Extractor
Want to use a specific function without the whole library? Here is the **Dependency Closure** for **Top 20** key functions.
#### To extract `inspect_random`:
> You need these **3** components:
`inspect, inspect_random, visualize`

#### To extract `viz_matmul`:
> You need these **2** components:
`visualize_matmul, viz_matmul`

#### To extract `viz_broadcast`:
> You need these **2** components:
`visualize_broadcast_add, viz_broadcast`

## 📑 Top-Level API Contents & Logic Flow
### 🔧 Functions
#### `inspect_random(shape: List[int] = <typer.models.OptionInfo object at 0x77291fd66210>, name: str = <typer.models.OptionInfo object at 0x77291fd66350>)`
> Generate a random tensor of the specified shape and run the inspector.
<details><summary>Full Docstring</summary>

```text
Generate a random tensor of the specified shape and run the inspector.
```
</details>


**Logic Flow:**
```mermaid
flowchart TD
    classDef input fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,rx:5,ry:5;
    classDef process fill:#fff,stroke:#bdbdbd,stroke-width:1px;
    classDef core_process fill:#fff9c4,stroke:#fbc02d,stroke-width:2px,rx:5,ry:5;
    classDef decision fill:#f3e5f5,stroke:#7b1fa2,stroke-width:1px,rx:5,ry:5,stroke-dasharray: 5 5;
    classDef output fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,rx:5,ry:5;
    Input(["<b>Input Data</b><br/>• shape: List[int]<br/>• name: str"]):::input
    Node1["Call: print"]:::process
    Input -->|"shape"| Node1
    Node2["<b>Call:</b> obj.astype<br/>⬇<br/>data"]:::process
    Input -->|"shape"| Node2
    Node3["Assign<br/>⬇<br/>mask"]:::process
    Input -->|"shape"| Node3
    Node4["<b>Call:</b> DLTensorInspector<br/>⬇<br/>inspector"]:::process
    Input -->|"name"| Node4
    Node2 -->|"data"| Node4
    Node5["Call: inspector.inspect"]:::process
    Node4 -->|"inspector"| Node5
    Node6["Call: inspector.visualize"]:::process
    Node4 -->|"inspector"| Node6
```

#### `viz_broadcast(shape_a: List[int] = <typer.models.OptionInfo object at 0x77291fd66ad0>, shape_b: List[int] = <typer.models.OptionInfo object at 0x77291fd66c10>)`
> Visualize Broadcasting Addition: A + B
<details><summary>Full Docstring</summary>

```text
Visualize Broadcasting Addition: A + B
```
</details>


**Logic Flow:**
```mermaid
flowchart TD
    classDef input fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,rx:5,ry:5;
    classDef process fill:#fff,stroke:#bdbdbd,stroke-width:1px;
    classDef core_process fill:#fff9c4,stroke:#fbc02d,stroke-width:2px,rx:5,ry:5;
    classDef decision fill:#f3e5f5,stroke:#7b1fa2,stroke-width:1px,rx:5,ry:5,stroke-dasharray: 5 5;
    classDef output fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,rx:5,ry:5;
    Input(["<b>Input Data</b><br/>• shape_a: List[int]<br/>• shape_b: List[int]"]):::input
    Node1["Call: print"]:::process
    Input -->|"shape_b"| Node1
    Input -->|"shape_a"| Node1
    Node2["<b>Call:</b> obj.astype<br/>⬇<br/>A"]:::process
    Input -->|"shape_a"| Node2
    Node3["<b>Call:</b> obj.astype<br/>⬇<br/>B"]:::process
    Input -->|"shape_b"| Node3
    Node4["Call: OpVisualizer.visualize_broadcast_add"]:::process
    Node3 -->|"B"| Node4
    Node2 -->|"A"| Node4
```

#### `viz_matmul(m: int = <typer.models.OptionInfo object at 0x77291fd665d0>, k: int = <typer.models.OptionInfo object at 0x77291fd66710>, n: int = <typer.models.OptionInfo object at 0x77291fd66850>)`
> Visualize Matrix Multiplication: (M, K) @ (K, N) -> (M, N)
<details><summary>Full Docstring</summary>

```text
Visualize Matrix Multiplication: (M, K) @ (K, N) -> (M, N)
```
</details>


**Logic Flow:**
```mermaid
flowchart TD
    classDef input fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,rx:5,ry:5;
    classDef process fill:#fff,stroke:#bdbdbd,stroke-width:1px;
    classDef core_process fill:#fff9c4,stroke:#fbc02d,stroke-width:2px,rx:5,ry:5;
    classDef decision fill:#f3e5f5,stroke:#7b1fa2,stroke-width:1px,rx:5,ry:5,stroke-dasharray: 5 5;
    classDef output fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,rx:5,ry:5;
    Input(["<b>Input Data</b><br/>• m: int<br/>• k: int<br/>• n: int"]):::input
    Node1["Call: print"]:::process
    Input -->|"k"| Node1
    Input -->|"n"| Node1
    Input -->|"m"| Node1
    Node2["<b>Call:</b> obj.astype<br/>⬇<br/>A"]:::process
    Input -->|"k"| Node2
    Input -->|"m"| Node2
    Node3["<b>Call:</b> obj.astype<br/>⬇<br/>B"]:::process
    Input -->|"n"| Node3
    Input -->|"k"| Node3
    Node4["Call: OpVisualizer.visualize_matmul"]:::process
    Node3 -->|"B"| Node4
    Node2 -->|"A"| Node4
```

#### `viz_relu(shape: List[int] = <typer.models.OptionInfo object at 0x77291fd66d50>)`
> Visualize ReLU Activation
<details><summary>Full Docstring</summary>

```text
Visualize ReLU Activation
```
</details>


**Logic Flow:**
```mermaid
flowchart TD
    classDef input fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,rx:5,ry:5;
    classDef process fill:#fff,stroke:#bdbdbd,stroke-width:1px;
    classDef core_process fill:#fff9c4,stroke:#fbc02d,stroke-width:2px,rx:5,ry:5;
    classDef decision fill:#f3e5f5,stroke:#7b1fa2,stroke-width:1px,rx:5,ry:5,stroke-dasharray: 5 5;
    classDef output fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,rx:5,ry:5;
    Input(["<b>Input Data</b><br/>• shape: List[int]"]):::input
    Node1["Call: print"]:::process
    Input -->|"shape"| Node1
    Node2["<b>Op:</b> Mult<br/>⬇<br/>A"]:::process
    Input -->|"shape"| Node2
    Node3["Call: OpVisualizer.visualize_activation"]:::process
    Node2 -->|"A"| Node3
```

---

## Documentation for `TensorVis.op_viz`

**Sources:**
- Tensorvis_dynamic_4_file_.._TensorVis_TensorVis_op_viz.py_candidate_1_TensorVis.op_viz.md
- Tensorvis_dynamic_4_file_.._TensorVis_TensorVis_op_viz.py_candidate_3_op_viz.py.md

<!-- source: Tensorvis_dynamic_4_file_.._TensorVis_TensorVis_op_viz.py_candidate_1_TensorVis.op_viz.md -->

# Documentation for `TensorVis.op_viz`
> **Discovered via:** `file` (original input: `../TensorVis/TensorVis/op_viz.py`)

> **Note:** Resolved as `module` for `TensorVis.op_viz`.

**File Path:** `/data2/TensorVis/TensorVis/op_viz.py`

## 🧾 Metadata & Diagnostics
- **Used candidate:** `TensorVis.op_viz` (resolved)
### Tried Candidates
| Candidate | Hint | Status | Error |
| :--- | :--- | :--- | :--- |
| `TensorVis.op_viz` | resolved | success | `` |

- **Run Mode:** dynamic import (module)
### sys.path (top 10 entries)
```text
/
/data2
/data2/TensorVis
/data2/TensorVis/TensorVis
/home/nicai_zht/miniconda3/envs/zht/bin
/home/nicai_zht/software/AIUPred-2.1.2
/home/nicai_zht/miniconda3/envs/zht/lib/python313.zip
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13/lib-dynload
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13/site-packages
```

## 🚦 Navigator: How to Drive
This section helps you understand how to run this library from the command line or entry points.
- ✅ **Script Entry Point**: This module contains an `if __name__ == '__main__':` block, meaning it can be run directly.

### 🐍 Python API Usage (Inferred)
Since no CLI entry point was found, here are the likely **Python API entry points** for your script:

#### 🚀 Top 10 Recommended Entry Points
| Type | API | Description |
| :--- | :--- | :--- |
| `C` | **TensorVis.op_viz.OpVisualizer**() | 【张量手术台】(Tensor Operation Visualizer) |

> **Note:** Bold parameters are required. Others are optional.

#### 🧩 Code Snippets (Auto-Generated)
```python
import TensorVis.op_viz

# --- Top 10 Core Classes Initialization ---
# 1. OpVisualizer
opvisualizer = TensorVis.op_viz.OpVisualizer()

```

_No explicit `argparse` configuration detected in the main module._


## 📊 Network & Architecture Analysis
### 🌍 Top 20 External Dependencies
| Library | Usage Count |
| :--- | :--- |
| **_frozen_importlib_external** | 1 |
| **_frozen_importlib** | 1 |


### 🕸️ Network Metrics (Advanced)
#### 👑 Top 20 Modules by PageRank (Authority)
| Rank | Module | Score | Type | Role |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `_frozen_importlib_external` | 0.3701 | External | External Lib |
| 2 | `_frozen_importlib` | 0.3701 | External | External Lib |
| 3 | `TensorVis.op_viz` | 0.2597 | Internal | Data Processing |


### 🗺️ Dependency & Architecture Map
```mermaid
graph TD
    classDef core fill:#f96,stroke:#333,stroke-width:2px;
    classDef external fill:#9cf,stroke:#333,stroke-width:1px;
    id_0["op_viz"] -.-> id_2["_frozen_importlib_external"]
    class id_0 core;
    class id_2 external;
    id_0["op_viz"] -.-> id_1["_frozen_importlib"]
    class id_0 core;
    class id_1 external;
```

## 🚀 Global Execution Flow & Extraction Guide
This graph visualizes how data flows between functions across the entire project.
```mermaid
graph TD
    classDef main fill:#f9f,stroke:#333,stroke-width:2px;
    classDef func fill:#fff,stroke:#333,stroke-width:1px;
    f_3["visualize_matmul"] -->|ax_A<br>A| f_1["_plot_matrix"]
    class f_3 func;
    class f_1 func;
    f_3["visualize_matmul"] -->|ax_B<br>B| f_1["_plot_matrix"]
    class f_3 func;
    class f_1 func;
    f_3["visualize_matmul"] -->|ax_C<br>C| f_1["_plot_matrix"]
    class f_3 func;
    class f_1 func;
    f_2["visualize_broadcast_add"] -->|A| f_1["_plot_matrix"]
    class f_2 func;
    class f_1 func;
    f_2["visualize_broadcast_add"] -->|B| f_1["_plot_matrix"]
    class f_2 func;
    class f_1 func;
    f_2["visualize_broadcast_add"] -->|C| f_1["_plot_matrix"]
    class f_2 func;
    class f_1 func;
    f_0["Main_Script"] -->|Inputs<br>Weights| f_3["visualize_matmul"]
    class f_0 main;
    class f_3 func;
    f_0["Main_Script"] -->|Features<br>Bias| f_2["visualize_broadcast_add"]
    class f_0 main;
    class f_2 func;
```

### ✂️ Navigator: Snippet Extractor
Want to use a specific function without the whole library? Here is the **Dependency Closure** for **Top 20** key functions.
#### To extract `Main_Script`:
> You need these **4** components:
`Main_Script, _plot_matrix, visualize_broadcast_add, visualize_matmul`

#### To extract `visualize_matmul`:
> You need these **2** components:
`_plot_matrix, visualize_matmul`

#### To extract `visualize_broadcast_add`:
> You need these **2** components:
`_plot_matrix, visualize_broadcast_add`

## 📑 Top-Level API Contents & Logic Flow
### 📦 Classes
#### `class OpVisualizer()`
【张量手术台】(Tensor Operation Visualizer)

| Method | Signature | Description |
| :--- | :--- | :--- |
| **visualize_broadcast_add** | `(A, B, title='Broadcasting Addition (Bias Add)')` | 可视化广播加法 C = A + B |
| **visualize_matmul** | `(A, B, title='Matrix Multiplication (Linear Layer)')` | 可视化矩阵乘法 C = A @ B |

---
<!-- source: Tensorvis_dynamic_4_file_.._TensorVis_TensorVis_op_viz.py_candidate_3_op_viz.py.md -->

# Documentation for `TensorVis.op_viz`
> **Discovered via:** `file` (original input: `../TensorVis/TensorVis/op_viz.py`)

> **Note:** Analyzed local file/package at `/data2/TensorVis/TensorVis/op_viz.py`.

**File Path:** `/data2/TensorVis/TensorVis/op_viz.py`

## 🧾 Metadata & Diagnostics
- **Used candidate:** `TensorVis.op_viz` (constructed_from_file)
### Tried Candidates
| Candidate | Hint | Status | Error |
| :--- | :--- | :--- | :--- |
| `TensorVis.op_viz` | constructed_from_file | success | `` |

- **Run Mode:** dynamic import (module)
### sys.path (top 10 entries)
```text
/
/data2
/data2/TensorVis
/data2/TensorVis/TensorVis
/home/nicai_zht/miniconda3/envs/zht/bin
/home/nicai_zht/software/AIUPred-2.1.2
/home/nicai_zht/miniconda3/envs/zht/lib/python313.zip
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13/lib-dynload
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13/site-packages
```

## 🚦 Navigator: How to Drive
This section helps you understand how to run this library from the command line or entry points.
- ✅ **Script Entry Point**: This module contains an `if __name__ == '__main__':` block, meaning it can be run directly.

### 🐍 Python API Usage (Inferred)
Since no CLI entry point was found, here are the likely **Python API entry points** for your script:

#### 🚀 Top 10 Recommended Entry Points
| Type | API | Description |
| :--- | :--- | :--- |
| `C` | **TensorVis.op_viz.OpVisualizer**() | 【张量手术台】(Tensor Operation Visualizer) |

> **Note:** Bold parameters are required. Others are optional.

#### 🧩 Code Snippets (Auto-Generated)
```python
import TensorVis.op_viz

# --- Top 10 Core Classes Initialization ---
# 1. OpVisualizer
opvisualizer = TensorVis.op_viz.OpVisualizer()

```

_No explicit `argparse` configuration detected in the main module._


## 📊 Network & Architecture Analysis
### 🌍 Top 20 External Dependencies
| Library | Usage Count |
| :--- | :--- |
| **_frozen_importlib_external** | 1 |
| **_frozen_importlib** | 1 |


### 🕸️ Network Metrics (Advanced)
#### 👑 Top 20 Modules by PageRank (Authority)
| Rank | Module | Score | Type | Role |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `_frozen_importlib_external` | 0.3701 | External | External Lib |
| 2 | `_frozen_importlib` | 0.3701 | External | External Lib |
| 3 | `TensorVis.op_viz` | 0.2597 | Internal | Data Processing |


### 🗺️ Dependency & Architecture Map
```mermaid
graph TD
    classDef core fill:#f96,stroke:#333,stroke-width:2px;
    classDef external fill:#9cf,stroke:#333,stroke-width:1px;
    id_0["op_viz"] -.-> id_2["_frozen_importlib_external"]
    class id_0 core;
    class id_2 external;
    id_0["op_viz"] -.-> id_1["_frozen_importlib"]
    class id_0 core;
    class id_1 external;
```

## 🚀 Global Execution Flow & Extraction Guide
This graph visualizes how data flows between functions across the entire project.
```mermaid
graph TD
    classDef main fill:#f9f,stroke:#333,stroke-width:2px;
    classDef func fill:#fff,stroke:#333,stroke-width:1px;
    f_3["visualize_matmul"] -->|ax_A<br>A| f_1["_plot_matrix"]
    class f_3 func;
    class f_1 func;
    f_3["visualize_matmul"] -->|ax_B<br>B| f_1["_plot_matrix"]
    class f_3 func;
    class f_1 func;
    f_3["visualize_matmul"] -->|ax_C<br>C| f_1["_plot_matrix"]
    class f_3 func;
    class f_1 func;
    f_2["visualize_broadcast_add"] -->|A| f_1["_plot_matrix"]
    class f_2 func;
    class f_1 func;
    f_2["visualize_broadcast_add"] -->|B| f_1["_plot_matrix"]
    class f_2 func;
    class f_1 func;
    f_2["visualize_broadcast_add"] -->|C| f_1["_plot_matrix"]
    class f_2 func;
    class f_1 func;
    f_0["Main_Script"] -->|Inputs<br>Weights| f_3["visualize_matmul"]
    class f_0 main;
    class f_3 func;
    f_0["Main_Script"] -->|Features<br>Bias| f_2["visualize_broadcast_add"]
    class f_0 main;
    class f_2 func;
```

### ✂️ Navigator: Snippet Extractor
Want to use a specific function without the whole library? Here is the **Dependency Closure** for **Top 20** key functions.
#### To extract `Main_Script`:
> You need these **4** components:
`Main_Script, _plot_matrix, visualize_broadcast_add, visualize_matmul`

#### To extract `visualize_matmul`:
> You need these **2** components:
`_plot_matrix, visualize_matmul`

#### To extract `visualize_broadcast_add`:
> You need these **2** components:
`_plot_matrix, visualize_broadcast_add`

## 📑 Top-Level API Contents & Logic Flow
### 📦 Classes
#### `class OpVisualizer()`
【张量手术台】(Tensor Operation Visualizer)

| Method | Signature | Description |
| :--- | :--- | :--- |
| **visualize_broadcast_add** | `(A, B, title='Broadcasting Addition (Bias Add)')` | 可视化广播加法 C = A + B |
| **visualize_matmul** | `(A, B, title='Matrix Multiplication (Linear Layer)')` | 可视化矩阵乘法 C = A @ B |

---

## Documentation for `op_viz`

**Sources:**
- Tensorvis_dynamic_4_file_.._TensorVis_TensorVis_op_viz.py_candidate_2_op_viz.md

<!-- source: Tensorvis_dynamic_4_file_.._TensorVis_TensorVis_op_viz.py_candidate_2_op_viz.md -->

# Documentation for `op_viz`
> **Discovered via:** `file` (original input: `../TensorVis/TensorVis/op_viz.py`)

> **Note:** Resolved as `module` for `op_viz`.

**File Path:** `/data2/TensorVis/TensorVis/op_viz.py`

## 🧾 Metadata & Diagnostics
- **Used candidate:** `op_viz` (resolved)
### Tried Candidates
| Candidate | Hint | Status | Error |
| :--- | :--- | :--- | :--- |
| `op_viz` | resolved | success | `` |

- **Run Mode:** dynamic import (module)
### sys.path (top 10 entries)
```text
/
/data2
/data2/TensorVis
/data2/TensorVis/TensorVis
/home/nicai_zht/miniconda3/envs/zht/bin
/home/nicai_zht/software/AIUPred-2.1.2
/home/nicai_zht/miniconda3/envs/zht/lib/python313.zip
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13/lib-dynload
/home/nicai_zht/miniconda3/envs/zht/lib/python3.13/site-packages
```

## 🚦 Navigator: How to Drive
This section helps you understand how to run this library from the command line or entry points.
- ✅ **Script Entry Point**: This module contains an `if __name__ == '__main__':` block, meaning it can be run directly.

### 🐍 Python API Usage (Inferred)
Since no CLI entry point was found, here are the likely **Python API entry points** for your script:

#### 🚀 Top 10 Recommended Entry Points
| Type | API | Description |
| :--- | :--- | :--- |
| `C` | **op_viz.OpVisualizer**() | 【张量手术台】(Tensor Operation Visualizer) |

> **Note:** Bold parameters are required. Others are optional.

#### 🧩 Code Snippets (Auto-Generated)
```python
import op_viz

# --- Top 10 Core Classes Initialization ---
# 1. OpVisualizer
opvisualizer = op_viz.OpVisualizer()

```

_No explicit `argparse` configuration detected in the main module._


## 📊 Network & Architecture Analysis
### 🌍 Top 20 External Dependencies
| Library | Usage Count |
| :--- | :--- |
| **_frozen_importlib_external** | 1 |
| **_frozen_importlib** | 1 |


### 🕸️ Network Metrics (Advanced)
#### 👑 Top 20 Modules by PageRank (Authority)
| Rank | Module | Score | Type | Role |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `_frozen_importlib_external` | 0.3701 | External | External Lib |
| 2 | `_frozen_importlib` | 0.3701 | External | External Lib |
| 3 | `op_viz` | 0.2597 | Internal | Data Processing |


### 🗺️ Dependency & Architecture Map
```mermaid
graph TD
    classDef core fill:#f96,stroke:#333,stroke-width:2px;
    classDef external fill:#9cf,stroke:#333,stroke-width:1px;
    id_0["op_viz"] -.-> id_2["_frozen_importlib_external"]
    class id_0 core;
    class id_2 external;
    id_0["op_viz"] -.-> id_1["_frozen_importlib"]
    class id_0 core;
    class id_1 external;
```

## 🚀 Global Execution Flow & Extraction Guide
This graph visualizes how data flows between functions across the entire project.
```mermaid
graph TD
    classDef main fill:#f9f,stroke:#333,stroke-width:2px;
    classDef func fill:#fff,stroke:#333,stroke-width:1px;
    f_3["visualize_matmul"] -->|ax_A<br>A| f_1["_plot_matrix"]
    class f_3 func;
    class f_1 func;
    f_3["visualize_matmul"] -->|ax_B<br>B| f_1["_plot_matrix"]
    class f_3 func;
    class f_1 func;
    f_3["visualize_matmul"] -->|ax_C<br>C| f_1["_plot_matrix"]
    class f_3 func;
    class f_1 func;
    f_2["visualize_broadcast_add"] -->|A| f_1["_plot_matrix"]
    class f_2 func;
    class f_1 func;
    f_2["visualize_broadcast_add"] -->|B| f_1["_plot_matrix"]
    class f_2 func;
    class f_1 func;
    f_2["visualize_broadcast_add"] -->|C| f_1["_plot_matrix"]
    class f_2 func;
    class f_1 func;
    f_0["Main_Script"] -->|Inputs<br>Weights| f_3["visualize_matmul"]
    class f_0 main;
    class f_3 func;
    f_0["Main_Script"] -->|Features<br>Bias| f_2["visualize_broadcast_add"]
    class f_0 main;
    class f_2 func;
```

### ✂️ Navigator: Snippet Extractor
Want to use a specific function without the whole library? Here is the **Dependency Closure** for **Top 20** key functions.
#### To extract `Main_Script`:
> You need these **4** components:
`Main_Script, _plot_matrix, visualize_broadcast_add, visualize_matmul`

#### To extract `visualize_matmul`:
> You need these **2** components:
`_plot_matrix, visualize_matmul`

#### To extract `visualize_broadcast_add`:
> You need these **2** components:
`_plot_matrix, visualize_broadcast_add`

## 📑 Top-Level API Contents & Logic Flow
### 📦 Classes
#### `class OpVisualizer()`
【张量手术台】(Tensor Operation Visualizer)

| Method | Signature | Description |
| :--- | :--- | :--- |
| **visualize_broadcast_add** | `(A, B, title='Broadcasting Addition (Bias Add)')` | 可视化广播加法 C = A + B |
| **visualize_matmul** | `(A, B, title='Matrix Multiplication (Linear Layer)')` | 可视化矩阵乘法 C = A @ B |

---
