```mermaid
flowchart TD
    A["User"] --> B["React + TypeScript Frontend"]
    B --> C["FastAPI Backend"]
    C --> D["Input Validation"]
    D --> E["Venue Filtering"]
    E --> F["Travel Time Estimation"]
    F --> G["Fairness Ranking Algorithm"]
    G --> H["Top 3–5 Venue Recommendations"]
    H --> B
    C --> I[("PostgreSQL Database")]
    C --> J["OSRM / OpenStreetMap Routing"]
```