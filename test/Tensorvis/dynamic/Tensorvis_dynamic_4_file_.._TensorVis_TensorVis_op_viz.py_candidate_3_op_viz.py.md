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

