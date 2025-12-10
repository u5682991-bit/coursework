"""
Tests for DatabaseManager class.
"""

import pytest
import pandas as pd
from src.data_access.db_manager import DatabaseManager


class TestDatabaseManager:
    
    def test_initialization(self, temp_db_file):
        """Check initial state."""
        db_manager = DatabaseManager(temp_db_file)
        assert db_manager.db_path == temp_db_file
        assert db_manager.connection is None
    
    def test_connect(self, temp_db_file):
        """Test database connection."""
        db_manager = DatabaseManager(temp_db_file)
        db_manager.connect()
        
        assert db_manager.connection is not None
        db_manager.close()
    
    def test_save_and_load_dataframe(self, temp_db_file, sample_covid_data):
        """Save and retrieve DataFrame."""
        db_manager = DatabaseManager(temp_db_file)
        db_manager.connect()
        
        table_name = "covid_data"
        db_manager.save_dataframe(sample_covid_data, table_name)
        
        loaded_df = db_manager.load_dataframe(table_name)
        
        assert isinstance(loaded_df, pd.DataFrame)
        assert len(loaded_df) == len(sample_covid_data)
        assert list(loaded_df.columns) == list(sample_covid_data.columns)
        
        db_manager.close()
    
    def test_execute_query(self, temp_db_file, sample_covid_data):
        """Run SQL query and get results."""
        db_manager = DatabaseManager(temp_db_file)
        db_manager.connect()
        
        db_manager.save_dataframe(sample_covid_data, "covid_data")
        
        query = "SELECT * FROM covid_data WHERE location = 'USA'"
        result = db_manager.execute_query(query)
        
        assert isinstance(result, pd.DataFrame)
        assert len(result) == 2
        
        db_manager.close()
    
    def test_context_manager(self, temp_db_file, sample_covid_data):
        """Use with statement for auto cleanup."""
        with DatabaseManager(temp_db_file) as db_manager:
            db_manager.save_dataframe(sample_covid_data, "test_table")
            df = db_manager.load_dataframe("test_table")
            assert len(df) == len(sample_covid_data)
    
    def test_create_record(self, temp_db_file, sample_covid_data):
        """Test CRUD: Create."""
        with DatabaseManager(temp_db_file) as db:
            db.save_dataframe(sample_covid_data, "covid_data")
            
            new_record = {
                'location': 'Test',
                'date': '2023-01-01',
                'total_cases': 100,
                'total_deaths': 5,
                'new_cases': 10,
                'new_deaths': 1
            }
            record_id = db.create_record("covid_data", new_record)
            assert record_id > 0
    
    def test_read_records(self, temp_db_file, sample_covid_data):
        """Test CRUD: Read with filters."""
        with DatabaseManager(temp_db_file) as db:
            db.save_dataframe(sample_covid_data, "covid_data")
            
            result = db.read_records("covid_data", filters={'location': 'USA'})
            assert len(result) == 2
            
            result_limited = db.read_records("covid_data", limit=3)
            assert len(result_limited) == 3
    
    def test_update_record(self, temp_db_file, sample_covid_data):
        """Test CRUD: Update."""
        with DatabaseManager(temp_db_file) as db:
            df = sample_covid_data.copy()
            df.insert(0, 'id', range(1, len(df) + 1))
            db.save_dataframe(df, "covid_data")
            
            rows = db.update_record("covid_data", 1, {'total_cases': 999})
            assert rows == 1
            
            updated = db.read_records("covid_data", filters={'id': 1})
            assert updated['total_cases'].iloc[0] == 999
    
    def test_delete_record(self, temp_db_file, sample_covid_data):
        """Test CRUD: Delete."""
        with DatabaseManager(temp_db_file) as db:
            df = sample_covid_data.copy()
            df.insert(0, 'id', range(1, len(df) + 1))
            db.save_dataframe(df, "covid_data")
            
            initial_count = len(db.read_records("covid_data"))
            
            rows = db.delete_record("covid_data", 1)
            assert rows == 1
            
            final_count = len(db.read_records("covid_data"))
            assert final_count == initial_count - 1
