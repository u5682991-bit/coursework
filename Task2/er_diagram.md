erDiagram
    
    Customer {
        int Member_number PK
    }

    Transaction {
        int Transaction_id PK
        int Member_number FK
        date Date
    }

    Item {
        int Item_id PK
        string itemDescription
    }

    TransactionItem {
        int id PK
        int Transaction_id FK
        int Item_id FK
    }

    Customer ||--o{ Transaction : has
    Transaction ||--o{ TransactionItem : contains
    Item ||--o{ TransactionItem : includes
