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

