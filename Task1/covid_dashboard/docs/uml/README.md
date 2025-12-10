# UML Diagrams

This directory contains UML diagrams for the COVID-19 Dashboard project.

## Included Diagrams

### Class Diagram
`class_diagram.png` - Shows the class structure and relationships

### ER Diagram
`er_diagram.png` - Entity-Relationship diagram for the database schema

## How to Generate Diagrams

You can use tools like:
- PlantUML
- Draw.io
- Lucidchart
- Visual Paradigm

## Class Diagram Overview

```plantuml
@startuml

package "data_access" {
    class DataLoader {
        - file_path: Path
        - _data: DataFrame
        + load_data(): DataFrame
        + get_columns(): list
        + get_shape(): tuple
    }
    
    class DatabaseManager {
        - db_path: Path
        - connection: Connection
        + connect(): void
        + save_dataframe(): void
        + load_dataframe(): DataFrame
        + execute_query(): DataFrame
    }
}

package "processing" {
    class DataCleaner {
        + remove_duplicates(): DataFrame
        + handle_missing_values(): DataFrame
        + convert_data_types(): DataFrame
        + remove_outliers(): DataFrame
    }
    
    class DataFilter {
        + filter_by_country(): DataFrame
        + filter_by_date_range(): DataFrame
        + filter_by_column_value(): DataFrame
        + filter_columns(): DataFrame
    }
    
    class DataSummarizer {
        + get_basic_stats(): DataFrame
        + aggregate_by_country(): DataFrame
        + aggregate_by_date(): DataFrame
        + calculate_rolling_average(): DataFrame
    }
}

package "presentation" {
    class CommandLineInterface {
        - parser: ArgumentParser
        + parse_args(): Namespace
        + display_menu(): str
        + display_message(): void
    }
    
    class ChartGenerator {
        - output_dir: Path
        + create_line_chart(): Figure
        + create_bar_chart(): Figure
        + create_map(): Figure
        + save_chart(): void
    }
    
    class TableFormatter {
        + format_dataframe(): str
        + create_summary_table(): str
        + display_table(): void
        + export_to_csv(): void
    }
}

package "ui" {
    class StreamlitApp {
        + setup_page(): void
        + run(): void
        + create_sidebar(): void
        + show_charts(): void
    }
}

DataLoader --> DatabaseManager
DataCleaner --> DataFilter
DataFilter --> DataSummarizer
CommandLineInterface --> ChartGenerator
ChartGenerator --> TableFormatter
StreamlitApp --> ChartGenerator

@enduml
```

## ER Diagram Overview

```
COVID_DATA
├── id (PK)
├── location
├── date
├── total_cases
├── new_cases
├── total_deaths
├── new_deaths
├── total_tests
└── ... (other fields)
```

---

**Note**: Actual diagram images should be created using proper UML tools and saved as PNG files in this directory.
