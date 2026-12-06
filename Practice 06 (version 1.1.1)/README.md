# Phase 3
**Course:** CSC6302 – Database Principles  
**Project version:** v1.1.1 
**Author:** Paullenne Matthews


## Project structure

```text
Module6_SkiResort_Package/
├── SourceCode/
│   ├── SkiResortApplication.py
│   ├── SkiResortBusinessLogic.py
│   └── SkiResortDAL.py
├── DesignDocuments/
│   ├── Activity_*.puml       (5 activity diagrams)
│   ├── Class_*.puml          (3 class diagrams)
│   └── Sequence_*.puml       (5 sequence diagrams)
└── README.md
```

## Architecture
*In addition to the module 5 attachments...*
- **Application layer:** communicates with the user, gathers input, and displays results.
- **Business logic layer:** validates input and coordinates each workflow.
- **Data access layer (DAL):** is the only layer that communicates with MySQL.



## Visual report exports

**Requirements:**
- A stakeholder-facing report of all-inclusive pass and ticket sales, visually presented and exported in a format that can be uploaded to PowerPoint.
- A customer-facing daily snow report showing currently open trails, exported in a visual format.

## UML files

The `DesignDocuments` folder contains:
- Five activity diagrams (one per workflow)
- Three class diagrams (one for each required class)
- Five sequence diagrams (one per workflow)

Open `.puml` files in VS Code with a PlantUML extension.
